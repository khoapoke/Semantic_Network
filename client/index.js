import {
  drawGraph,
  animateActivation,
  resetGraphStyles,
  highlightKnownVariables,
} from "./Graph.js";
import {
  renderActiveList,
  renderMatrix,
  renderFormulasUsed,
} from "./renderData.js";

// Data definitions for Triangle and Quadrilateral networks
const networkData = {
  triangle: {
    name: "Tam giác",
    listVar: [
      "alpha_tri",
      "beta_tri",
      "delta_tri",
      "a_tri",
      "b_tri",
      "c_tri",
      "p_tri",
      "s_tri",
      "ha_tri",
      "hb_tri",
      "hc_tri",
    ],
    varLabels: {
      alpha_tri: "Góc α (°)",
      beta_tri: "Góc β (°)",
      delta_tri: "Góc γ (°)",
      a_tri: "Cạnh a",
      b_tri: "Cạnh b",
      c_tri: "Cạnh c",
      p_tri: "Nửa chu vi p",
      s_tri: "Diện tích S",
      ha_tri: "Đường cao ha",
      hb_tri: "Đường cao hb",
      hc_tri: "Đường cao hc",
    },
    // Trường Calcu: chỉ hiện thị chuỗi minh họa cho người dùng
    // phải để tên các biến phải có trong danh sách List mỗi công thức
    result: {
      r1: {
        Calcu: "α + β + γ = 180°",
        List: ["alpha_tri", "beta_tri", "delta_tri"],
      },
      r2: {
        Calcu: "a/sin(α) = b/sin(β)",
        List: ["a_tri", "alpha_tri", "b_tri", "beta_tri"],
      },
      r3: {
        Calcu: "b/sin(β) = c/sin(γ)",
        List: ["b_tri", "beta_tri", "c_tri", "delta_tri"],
      },
      r4: {
        Calcu: "p = (a+b+c)/2",
        List: ["p_tri", "a_tri", "b_tri", "c_tri"],
      },
      r5: {
        Calcu: "S = √(p(p-a)(p-b)(p-c))",
        List: ["s_tri", "p_tri", "a_tri", "b_tri", "c_tri"],
      },
      r6: { Calcu: "S = (ha × a)/2", List: ["s_tri", "ha_tri", "a_tri"] },
      r7: { Calcu: "S = (hb × b)/2", List: ["s_tri", "hb_tri", "b_tri"] },
      r8: { Calcu: "S = (hc × c)/2", List: ["s_tri", "hc_tri", "c_tri"] },
    },
  },
  quadrilateral: {
    name: "Tứ giác",
    listVar: [
      "alpha_qua",
      "beta_qua",
      "delta_qua",
      "gamma_qua",
      "a_qua",
      "b_qua",
      "c_qua",
      "d_qua",
      "p_qua",
      "s_qua",
      "d1_qua",
      "d2_qua",
    ],
    varLabels: {
      alpha_qua: "Góc α (°)",
      beta_qua: "Góc β (°)",
      delta_qua: "Góc δ (°)",
      gamma_qua: "Góc γ (°)",
      a_qua: "Cạnh a",
      b_qua: "Cạnh b",
      c_qua: "Cạnh c",
      d_qua: "Cạnh d",
      p_qua: "Nửa chu vi p",
      s_qua: "Diện tích S",
      d1_qua: "Đường chéo d1",
      d2_qua: "Đường chéo d2",
    },
    result: {
      r1: {
        Calcu: "α + β + δ + γ = 360°",
        List: ["alpha_qua", "beta_qua", "delta_qua", "gamma_qua"],
      },
      r2: {
        Calcu: "p = (a+b+c+d)/2",
        List: ["a_qua", "b_qua", "c_qua", "d_qua", "p_qua"],
      },
      r3: {
        Calcu: "S = √(...) [Bretschneider α,δ]",
        List: [
          "alpha_qua",
          "delta_qua",
          "a_qua",
          "b_qua",
          "c_qua",
          "d_qua",
          "p_qua",
          "s_qua",
        ],
      },
      r4: {
        Calcu: "S = √(...) [Bretschneider β,γ]",
        List: [
          "beta_qua",
          "gamma_qua",
          "a_qua",
          "b_qua",
          "c_qua",
          "d_qua",
          "p_qua",
          "s_qua",
        ],
      },
      r5: {
        Calcu: "d1 = √(a²+d²-2ad·cos(α))",
        List: ["d1_qua", "a_qua", "d_qua", "alpha_qua"],
      },
      r6: {
        Calcu: "d1 = √(b²+c²-2bc·cos(δ))",
        List: ["d1_qua", "b_qua", "c_qua", "delta_qua"],
      },
      r7: {
        Calcu: "d2 = √(a²+b²-2ab·cos(β))",
        List: ["d2_qua", "a_qua", "b_qua", "beta_qua"],
      },
      r8: {
        Calcu: "d2 = √(d²+c²-2dc·cos(γ))",
        List: ["d2_qua", "d_qua", "c_qua", "gamma_qua"],
      },
    },
  },
};

let currentNetwork = null;
let globalVars = [];

// Initialize app
document.addEventListener("DOMContentLoaded", () => {
  initNetworkButtons();
  initCalculateButton();
});

// Handle network type selection
function initNetworkButtons() {
  const buttons = document.querySelectorAll(".network-btn");

  buttons.forEach((btn) => {
    btn.addEventListener("click", () => {
      const type = btn.dataset.type;

      // Update button states
      buttons.forEach((b) => b.classList.remove("active"));
      btn.classList.add("active");

      // Load network
      loadNetwork(type);
    });
  });
}

// Load selected network
function loadNetwork(type) {
  currentNetwork = type;
  const data = networkData[type];
  globalVars = data.listVar;

  // Update graph title
  document.getElementById(
    "graph-title",
  ).textContent = `Đồ thị mạng ngữ nghĩa ${data.name}`;

  // Hide placeholder, show graph
  document.getElementById("graph-placeholder").style.display = "none";

  // Reset previous graph styles
  resetGraphStyles();

  // Draw graph
  const svg = d3.select("#graph");
  svg.selectAll("*").remove();
  const allVars = new Set(data.listVar);
  drawGraph(svg, data.result, allVars);

  // Generate variable inputs
  generateVariableInputs(data);

  // Show variables section
  document.getElementById("variables-section").style.display = "block";

  // Hide result panel until calculation
  document.getElementById("result-panel").style.display = "none";

  // Send network data to server
  sendNetworkToServer(type, data);
}

// Generate input fields for variables
function generateVariableInputs(data) {
  const grid = document.getElementById("variables-grid");
  grid.innerHTML = "";

  data.listVar.forEach((varName, idx) => {
    const label = data.varLabels[varName] || varName;
    const html = `
      <div class="variable-input">
        <label for="var-${idx}">${label}</label>
        <input 
          type="number" 
          id="var-${idx}" 
          data-id="${idx}" 
          data-name="${varName}"
          placeholder="Nhập giá trị..."
          step="any"
        />
      </div>
    `;
    grid.insertAdjacentHTML("beforeend", html);
  });
}

// Send network data to server
async function sendNetworkToServer(type, data) {
  try {
    const payload = {
      type: type,
      result: data.result,
      listVar: data.listVar,
    };

    const res = await fetch("http://127.0.0.1:5000/api/network", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });

    if (!res.ok) {
      console.error("Server responded with", res.status);
    }
  } catch (err) {
    console.error("Failed to send network to server:", err);
  }
}

// Initialize calculate button
function initCalculateButton() {
  document
    .getElementById("calculate-btn")
    .addEventListener("click", async () => {
      if (!currentNetwork) {
        alert("Vui lòng chọn loại mạng ngữ nghĩa trước!");
        return;
      }

      // Gather input values
      const inputs = document.querySelectorAll(".variable-input input");
      const lstVarableKnown = [];

      inputs.forEach((input) => {
        const id = Number(input.dataset.id);
        const name = input.dataset.name;
        const value = parseFloat(input.value);

        if (!isNaN(value) && input.value.trim() !== "") {
          lstVarableKnown.push({ id, name, value });
        }
      });

      if (lstVarableKnown.length === 0) {
        alert("Vui lòng nhập ít nhất một giá trị biến!");
        return;
      }

      // Send to server for calculation
      await calculateValues(lstVarableKnown);
    });
}

// Send values to server and get results
async function calculateValues(lstVarableKnown) {
  try {
    const endpoint =
      currentNetwork === "triangle"
        ? "http://127.0.0.1:5000/api/value-triangle"
        : "http://127.0.0.1:5000/api/value-quadrilateral";

    const res = await fetch(endpoint, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ List: lstVarableKnown }),
    });

    const data = await res.json();

    if (!res.ok) {
      alert("Lỗi: " + (data.message || "Không xác định"));
      return;
    }

    // Show results
    displayResults(data, lstVarableKnown);
  } catch (err) {
    console.error("Failed to calculate:", err);
    alert("Lỗi kết nối đến server!");
  }
}

// Display calculation results
function displayResults(data, inputVars) {
  const resultPanel = document.getElementById("result-panel");
  resultPanel.style.display = "block";

  // Render active list
  renderActiveList(data["List_Active"], inputVars);

  // Render formulas used
  const formulaData = networkData[currentNetwork].result;
  renderFormulasUsed(data["List_Active"], formulaData);

  // Render matrix with variable names
  const varNames = networkData[currentNetwork].listVar;
  renderMatrix(data["Matrix"], varNames);

  // Run animation on graph
  animateActivation(inputVars, data["List_Active"]);

  // Scroll to results
  resultPanel.scrollIntoView({ behavior: "smooth" });
}
