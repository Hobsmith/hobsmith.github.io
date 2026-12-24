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
