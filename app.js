const results = document.querySelector("#results");
const rows = document.querySelector("tbody").rows;
const fileInput = document.querySelector("#report");
const message = document.querySelector("#error");

// One column per score range. An empty range has no probability estimate.
function showReport(title, groups) {
  document.querySelector("#source").textContent = title;
  for (const [index, group] of groups.entries()) {
    const column = index + 1;
    rows[0].cells[column].textContent = group.balls;
    rows[1].cells[column].textContent = group.outs;
    rows[2].cells[column].textContent = perHundred(group.outs, group.balls, "%");
    rows[3].cells[column].textContent = perHundred(group.boundaries, group.balls);
    rows[4].cells[column].textContent = perHundred(group.dots, group.balls);
  }
  const [eighties, nineties] = groups;
  let finding = "Both groups need at least one legal ball for a comparison.";
  if (eighties.balls && nineties.balls) {
    const difference = 100 * (nineties.outs / nineties.balls - eighties.outs / eighties.balls);
    finding = "Both groups have the same observed dismissal rate.";
    if (difference !== 0) {
      const direction = difference > 0 ? "higher" : "lower";
      finding = "In these data, dismissal risk in the nineties is " +
        Math.abs(difference).toFixed(2) + " percentage points " + direction + ".";
    }
  }
  document.querySelector("#finding").textContent = finding;
  message.textContent = "";
  results.hidden = false;
}

function perHundred(count, balls, suffix = "") {
  if (balls === 0) return "—";
  return (100 * count / balls).toFixed(2) + suffix;
}

document.querySelector("#demo").onclick = function () {
  fileInput.value = "";
  showReport("Worked example · made-up counts", [
    {balls: 100, outs: 4, boundaries: 12, dots: 40},
    {balls: 100, outs: 3, boundaries: 10, dots: 45}
  ]);
};

fileInput.onchange = async function () {
  const file = fileInput.files[0];
  if (!file) return;
  try {
    if (file.size > 1000000) throw new Error();
    const report = JSON.parse(await file.text());
    if (fileInput.files[0] !== file) return;
    if (report.format !== "nervous-nineties-v1" || report.bands.length !== 2 ||
        !["development", "test"].includes(report.split)) throw new Error();
    for (const group of report.bands) {
      for (const key of ["balls", "outs", "boundaries", "dots"]) {
        const count = group[key];
        if (!Number.isSafeInteger(count) || count < 0 || count > group.balls) throw new Error();
      }
    }
    const split = report.split === "test" ? "Held-out test" : "Development";
    showReport(split + " · " + report.matches + " ODI matches", report.bands);
  } catch {
    if (fileInput.files[0] !== file) return;
    results.hidden = true;
    message.textContent = "Choose a development.json or test.json created by analyze.py.";
  }
};
