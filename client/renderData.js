// Render the list of activated variables
export function renderActiveList(list, inputVars = []) {
  const container = document.querySelector("#active-list");

  if (!list || list.length === 0) {
    container.innerHTML = `
      <div class="no-results">
        <p>Không có biến nào được kích hoạt thêm.</p>
        <p class="hint">Thử nhập thêm giá trị hoặc kiểm tra lại dữ liệu.</p>
      </div>
    `;
    return;
  }

  let html = `
    <table class="active-table">
      <tr>
        <th>#</th>
        <th>Công thức</th>
        <th>Biến kích hoạt</th>
        <th>Giá trị</th>
      </tr>
  `;

  list.forEach((item, i) => {
    html += `
      <tr>
        <td>${i + 1}</td>
        <td><strong>r${item.NameFormula}</strong></td>
        <td><code>${item.VarActive}</code></td>
        <td><strong>${item.value.toFixed(4)}</strong></td>
      </tr>
    `;
  });

  html += `</table>`;
  container.innerHTML = html;
}

// Render formulas that were used in the activation
export function renderFormulasUsed(activeList, formulaData) {
  const container = document.querySelector("#formulas-used");

  if (!activeList || activeList.length === 0) {
    container.innerHTML = `<p class="no-data">Chưa có công thức nào được sử dụng.</p>`;
    return;
  }

  // Get unique formulas used
  const usedFormulas = new Set(
    activeList.map((item) => `r${item.NameFormula}`),
  );

  let html = "";

  usedFormulas.forEach((formulaId) => {
    const formula = formulaData[formulaId];
    if (formula) {
      // Find what variable this formula activated
      const activation = activeList.find(
        (item) => `r${item.NameFormula}` === formulaId,
      );

      html += `
        <div class="formula-item">
          <div class="formula-name">${formulaId}</div>
          <div class="formula-text">${formula.Calcu}</div>
          ${
            activation
              ? `<div class="formula-activates">→ Kích hoạt: <strong>${
                  activation.VarActive
                }</strong> = ${activation.value.toFixed(4)}</div>`
              : ""
          }
        </div>
      `;
    }
  });

  container.innerHTML =
    html || `<p class="no-data">Không có công thức được sử dụng.</p>`;
}

// Render the matrix with variable names as headers
export function renderMatrix(matrix, varNames = []) {
  const container = document.querySelector("#matrix-table");

  if (!matrix || matrix.length === 0) {
    container.innerHTML = `<p class="no-data">Không có dữ liệu ma trận.</p>`;
    return;
  }

  const numCols = matrix[0].length;

  // Create abbreviated variable names for headers
  const shortNames = varNames.map((name) => {
    // Extract just the main part (e.g., "alpha_tri" -> "α")
    const greekMap = {
      alpha: "α",
      beta: "β",
      gamma: "γ",
      delta: "δ",
    };

    for (const [key, val] of Object.entries(greekMap)) {
      if (name.includes(key)) {
        return val;
      }
    }

    // For other variables, take first letter(s)
    const parts = name.split("_");
    return parts[0].substring(0, 2);
  });

  let html = `<div class="matrix-wrapper"><table class="matrix-table">`;

  // Header row with variable names
  html += `<tr><th></th>`;
  for (let j = 0; j < numCols; j++) {
    html += `<th title="${varNames[j] || `V${j + 1}`}">${
      shortNames[j] || `V${j + 1}`
    }</th>`;
  }
  html += `</tr>`;

  // Data rows
  matrix.forEach((row, i) => {
    html += `<tr>`;
    html += `<td class="row-header">r${i + 1}</td>`;

    row.forEach((value) => {
      let cellClass = "matrix-cell ";
      if (value === 0) cellClass += "val-0";
      else if (value === -1) cellClass += "val-neg1";
      else if (value === 1) cellClass += "val-1";

      html += `<td class="${cellClass}">${value}</td>`;
    });

    html += `</tr>`;
  });

  html += `</table></div>`;
  container.innerHTML = html;
}
