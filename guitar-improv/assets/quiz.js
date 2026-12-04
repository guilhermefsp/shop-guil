/* Quiz: retrieval-practice questions with instant feedback.
 *
 *   Quiz.mount(el, [
 *     { q: 'Question?', a: ['opt 1', 'opt 2', 'opt 3', 'opt 4'], correct: 2, why: 'Explanation.' },
 *   ]);
 *
 * Write every option for a question with the same word count (and length if possible),
 * and vary which position is correct, so form never gives the answer away.
 */
(function () {
  const css = `
  .quiz-q { margin: 1.1rem 0 1.4rem; }
  .quiz-q p.q { font-family: var(--serif); font-size: 1rem; margin: 0 0 .5rem; }
  .quiz-q .opts { display: grid; grid-template-columns: 1fr 1fr; gap: .4rem; }
  .quiz-q button { text-align: left; font-weight: 500; }
  .quiz-q button.right { border-color: var(--good); color: var(--good); }
  .quiz-q button.wrong { border-color: var(--bad); color: var(--bad); text-decoration: line-through; }
  .quiz-q .why { margin-top: .45rem; color: var(--mute); min-height: 1.2em; }
  .quiz-score { font-weight: 600; }
  @media (max-width: 520px) { .quiz-q .opts { grid-template-columns: 1fr; } }`;

  function mount(el, questions) {
    if (!document.getElementById('quiz-css')) {
      const s = document.createElement('style'); s.id = 'quiz-css'; s.textContent = css; document.head.appendChild(s);
    }
    let firstTry = 0, answered = 0;
    const score = document.createElement('p'); score.className = 'quiz-score';
    questions.forEach((item, qi) => {
      const box = document.createElement('div'); box.className = 'quiz-q';
      box.innerHTML = `<p class="q">${qi + 1}. ${item.q}</p><div class="opts"></div><div class="why"></div>`;
      const opts = box.querySelector('.opts'), why = box.querySelector('.why');
      let tries = 0, done = false;
      item.a.forEach((text, i) => {
        const b = document.createElement('button'); b.textContent = text;
        b.onclick = () => {
          if (done) return;
          tries++;
          if (i === item.correct) {
            done = true; b.classList.add('right'); answered++;
            if (tries === 1) firstTry++;
            why.textContent = (tries === 1 ? 'Yes. ' : 'Got there. ') + (item.why || '');
            opts.querySelectorAll('button').forEach(x => x.disabled = x !== b);
            if (answered === questions.length)
              score.textContent = `${firstTry} / ${questions.length} right on the first try.` +
                (firstTry === questions.length ? ' Solid.' : ' Come back tomorrow and try again without peeking.');
          } else {
            b.classList.add('wrong'); b.disabled = true;
            why.textContent = 'Not that one. Try again.';
          }
        };
        opts.appendChild(b);
      });
      el.appendChild(box);
    });
    el.appendChild(score);
  }

  window.Quiz = { mount };
})();
