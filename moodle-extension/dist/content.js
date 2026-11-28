(function () {
  chrome.storage.local.remove(['lastPage'])

  if (window.location.href.includes('/review.php')) {
    console.log('Сторінка перегляду — не запускаємо')
    chrome.storage.local.set({ isQuiz: false })
    document.querySelectorAll('.exam-hint').forEach(el => el.remove())
    return
  }

  // === НОВА УНІВЕРСАЛЬНА ФУНКЦІЯ ПАРСИНГУ ТЕКСТУ ТА MATHJAX ===
  function getCleanText(element) {
    if (!element) return "";
    
    const clone = element.cloneNode(true);

    // Видаляємо візуальне сміття від MathJax
    const mathJaxGarbage = clone.querySelectorAll('.MathJax_Preview, .MathJax, .MJXZERO, .mjx-chtml, .MJX_Assistive_MathML');
    mathJaxGarbage.forEach(el => el.remove());

    // Знаходимо чистий LaTeX і замінюємо скрипти на текст
    const mathScripts = clone.querySelectorAll('script[type="math/tex"]');
    mathScripts.forEach(script => {
        const latexFormula = script.textContent; 
        const textNode = document.createTextNode(` ${latexFormula} `);
        script.replaceWith(textNode);
    });

    // Повертаємо чистий текст без зайвих пробілів
    return clone.textContent.replace(/\s+/g, ' ').trim();
  }
  // ==============================================================

  const queBlocks = document.querySelectorAll('.que')

  function showHints(quizData, results) {
    results.forEach((result, i) => {
      const block = queBlocks[i]
      if (!block) return

      const formulation = block.querySelector('.formulation')
      if (!formulation) return

      block.querySelector('.exam-hint')?.remove()

      const hint = document.createElement('div')
      hint.className = 'exam-hint'
      hint.style.cssText = `
        margin-top: 8px;
        padding: 6px 10px;
        background: rgba(100, 200, 100, 0);
        border-left: 3px solid #4caf4f00;
        border-radius: 4px;
        font-size: 13px;
        color: transparent;
        cursor: pointer;
        transition: color 0.2s;
        user-select: none;
        white-space: pre-line;
      `

      let hintText = ''

      if (result.type === 'matching' && result.results) {
        // Для співставлення залишаємо текст
        hintText = result.results.map(r => {
          const def = quizData[i].definitions.find(d => d.index === r.definition_index)
          const opt = quizData[i].options.find(o => o.index === r.option_index)
          return `${def?.text} → ${opt?.text}`
        }).join('\n')
      } else if (result.type === 'multiple' && result.correct_indexes) {
        // Для кількох відповідей виводимо номери
        hintText = result.correct_indexes.map(idx => idx + 1).join(', ')
      } else if (result.type === 'shortanswer' && result.text_answer) {
        // ДОДАНО: Якщо це питання з пустим полем, виводимо текст відповіді
        hintText = result.text_answer
      } else if (result.correct_index !== undefined) {
        // Для однієї відповіді виводимо просто її порядковий номер
        hintText = (result.correct_index + 1).toString()
      } else {
        hintText = "Не вдалося визначити"
      }

      hint.textContent = '| ' + hintText

      hint.addEventListener('mouseenter', () => {
        hint.style.color = '#00000052'
        hint.style.background = 'hsla(0, 0%, 100%, 0.00)'
      })
      hint.addEventListener('mouseleave', () => {
        hint.style.color = 'transparent'
        hint.style.background = 'rgba(255, 255, 255, 0.15)'
      })

      formulation.after(hint)
    })
  }

  if (queBlocks.length > 0) {
    const pageKey = window.location.href

    chrome.storage.local.get(['lastPage'], (data) => {
      if (data.lastPage === pageKey) {
        console.log('Запит вже був для цієї сторінки')
        return
      }

      const quizData = []

      queBlocks.forEach((block) => {
        // Застосовуємо очищення до ТЕКСТУ ПИТАННЯ
        const qtextElement = block.querySelector('.qtext') || block.querySelector('.content')
        const questionText = getCleanText(qtextElement)
        
        const rows = block.querySelectorAll('.answer tr')

        if (rows.length > 0 && block.querySelector('select')) {
          const options = []
          const firstSelect = block.querySelector('select')
          firstSelect?.querySelectorAll('option').forEach((opt, i) => {
            if (opt.value !== '0') options.push({ index: i - 1, text: opt.innerText.trim() })
          })

          const definitions = []
          rows.forEach((row, i) => {
            const defElement = row.querySelector('.text')
            const definition = getCleanText(defElement)
            if (definition) definitions.push({ index: i, text: definition })
          })

          quizData.push({ type: 'matching', question: questionText, options, definitions })
        } else {
          const answerList = []
          block.querySelectorAll('.answer .r0, .answer .r1, .answer .r2, .answer .r3, .answer .r4').forEach((row, i) => {
            const textElement = row.querySelector('span[lang]') || row.querySelector('.flex-fill') || row
            const text = getCleanText(textElement)
            if (text) answerList.push({ index: i, text })
          })

          if (answerList.length > 0) {
            // Звичайне тестове питання (Single / Multiple)
            const hasCheckbox = block.querySelector('.answer input[type="checkbox"]') !== null
            const type = hasCheckbox ? 'multiple' : 'single'
            quizData.push({ type, question: questionText, answers: answerList })
          } else {
            // ДОДАНО: Якщо варіантів немає, значить це поле для вводу (Short Answer)
            quizData.push({ type: 'shortanswer', question: questionText })
          }
        }
      })

      chrome.storage.local.set({ 
        lastPage: pageKey, 
        result: null, 
        isQuiz: true, 
        questionCount: quizData.length,
        quizData: quizData
      })

      fetch('http://localhost:8080/check', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ questions: quizData })
      })
      .then(r => r.json())
      .then(data => {
        chrome.storage.local.set({ result: data })
        showHints(quizData, data.results)
      })
      .catch(err => {
        console.error('Сервер недоступний:', err)
      })
    })
  } else {
    chrome.storage.local.set({ isQuiz: false })
  }
})()
