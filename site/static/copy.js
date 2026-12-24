// The site's one script, of our own (PI-HS-018). It puts a button beside the
// install line of the start page that copies the commands, and says when it has.
// Without it nothing is missing: the block opens and the commands can be selected.
for (const box of document.querySelectorAll(".install")) {
  const code = box.querySelector("pre code");
  if (!code || !navigator.clipboard) continue;
  const button = document.createElement("button");
  button.type = "button";
  button.className = "copy";
  button.textContent = "Copy";
  button.setAttribute("aria-label", "Copy the install commands");
  const said = document.createElement("span");
  said.className = "said";
  said.setAttribute("role", "status");
  let back;
  button.addEventListener("click", async () => {
    try {
      await navigator.clipboard.writeText(code.textContent);
      button.textContent = "Copied";
      said.textContent = "The install commands are copied.";
    } catch {
      // the browser would not copy: open the block and select the commands instead
      box.querySelector("details").open = true;
      getSelection().selectAllChildren(code);
      said.textContent = "Could not copy; the commands are open and selected.";
    }
    clearTimeout(back);
    back = setTimeout(() => { button.textContent = "Copy"; said.textContent = ""; }, 4000);
  });
  box.append(button, said);
}

// The run of the start page, played when the reader asks (PI-HS-019). The log
// stands whole without this; for a reader who asks for less motion it stays so,
// and the button is never shown. The lines come whole, one after the other, at
// the times of material/demo/history-2.txt: every pause between two printed
// times shortened alike (16 seconds of the run to one on the page), and lines
// printed in the same second 0.3 seconds apart, or 1.2 while the loop draws.
// At the line that was sent back the red loop draws itself from its start to its end, as a pen would. Stop, or Escape,
// shows the whole log at once. `?at=N` shows the page stopped at a moment, for a
// picture: the log just after line N came (3.5: the loop half drawn).
for (const play of document.querySelectorAll(".run > .play")) {
  if (matchMedia("(prefers-reduced-motion: reduce)").matches) break;
  const run = play.parentElement;
  const lines = [...run.querySelectorAll(".logline")];
  const button = play.querySelector(".play-button");
  const said = play.querySelector(".play-said");
  if (lines.length !== 8 || !button) break;
  // seconds after 10:05:47 at which each line was printed (history-2.txt)
  const clock = [0, 36, 166, 166, 166, 220, 299, 299];
  const SHORT = 16, SAME = 0.3, DRAW = 1.2;
  const loopAt = lines.findIndex((l) => l.classList.contains("back"));
  const pen = lines[loopAt].querySelector(".pen");
  // when each line comes on the page, in seconds; lines of one second follow
  // after SAME, and the line after the loop waits until it is drawn
  const when = [];
  let shift = 0;
  clock.forEach((c, i) => {
    if (i > 0 && c === clock[i - 1]) shift += i === loopAt + 1 ? DRAW : SAME;
    when.push(c / SHORT + shift);
  });
  let timers = [], drawing = null;
  const draw = (p) => {
    // p from 0 to 1: how much of the red has been drawn
    run.classList.toggle("drawn", p > 0);
    pen.style.strokeDasharray = "1 1";
    pen.style.strokeDashoffset = String(1 - p);
  };
  const show = (n) => lines.forEach((l, i) => l.classList.toggle("later", i >= n));
  const stand = (words) => {
    // the log as it stands without this script
    timers.forEach(clearTimeout); timers = [];
    if (drawing) { drawing.cancel(); drawing = null; }
    run.classList.remove("playing", "drawn");
    lines.forEach((l) => l.classList.remove("later"));
    pen.style.strokeDasharray = pen.style.strokeDashoffset = "";
    button.textContent = button.dataset.again;
    said.textContent = words;
  };
  const start = () => {
    stand("");
    run.classList.add("playing");
    show(0); draw(0);
    button.textContent = button.dataset.stop;
    said.textContent = play.dataset.playing;
    when.forEach((t, i) => timers.push(setTimeout(() => {
      show(i + 1);
      if (i === loopAt) {
        draw(0); run.classList.add("drawn");
        drawing = pen.animate([{ strokeDashoffset: 1 }, { strokeDashoffset: 0 }], { duration: DRAW * 1000, easing: "linear", fill: "forwards" });
      }
      if (i === lines.length - 1) timers.push(setTimeout(() => stand(play.dataset.ended), 400));
    }, t * 1000)));
  };
  button.addEventListener("click", () => run.classList.contains("playing") ? stand(play.dataset.stopped) : start());
  run.addEventListener("keydown", (e) => {
    if (e.key === "Escape" && run.classList.contains("playing")) { stand(play.dataset.stopped); button.focus(); }
  });
  play.hidden = false;
  const at = parseFloat(new URLSearchParams(location.search).get("at"));
  if (at >= 0) {
    run.classList.add("playing");
    show(Math.ceil(at));
    draw(Math.min(1, Math.max(0, at - loopAt)));
    button.textContent = button.dataset.stop;
  }
}
