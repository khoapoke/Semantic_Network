export function renderActiveList(list) {
    
  let html = `
    <table class="active-table">
      <tr>
        <th>#</th>
        <th>Tên biến</th>
        <th>Giá trị</th>
      </tr>
  `;

  list.forEach((item, i) => {
    html += `
      <tr>
        <td>${i + 1}</td>
        <td>${item.VarActive}</td>
        <td>${item.value.toFixed(4)}</td>
      </tr>
    `;
  });

  html += `</table>`;
  document.querySelector("#active-list").innerHTML = html;
}

export function renderMatrix(matrix) {
  let html = `<div class="matrix-grid">`;

  matrix.forEach((row) => {
    row.forEach((value) => {
      html += `
        <div class="matrix-cell ${value === 1 ? "active" : ""}">
          ${value}
        </div>
      `;
    });
  });

  html += `</div>`;
  document.querySelector("#matrix-table").innerHTML = html;
}
