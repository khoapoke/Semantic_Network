import { parseFormulas } from "./parser.js";
import { drawGraph } from "./Graph.js";
import { renderActiveList, renderMatrix } from "./renderData.js";
let globalVars = [];
document.getElementById("drawBtn").addEventListener("click", async () => {
  const svg = d3.select("#graph");
  svg.selectAll("*").remove();
  const input_var = document.querySelector(".input-varable");

  const input = document.getElementById("formulas").value.trim();
  if (!input) return;

  // parsing moved to parser.js
  const { result, allVars } = parseFormulas(input);

  globalVars = Array.from(allVars);
  Array.from(allVars).forEach((name, idx) => {
    const child = `
        <div class="box_input-varable" >
          <h5 class="name_varable">${name}</h5>
          <input class="input_value" type="number" data-id="${idx}" />
        </div>`;
    input_var.insertAdjacentHTML("beforeend", child);
  });

  // vẽ đồ thị

  console.log("Danh sách công thức:", result);

  drawGraph(svg, result, allVars);

  // console.log("Danh sách biến:", Array.from(allVars));

  // --- updated: send parsed graph to Flask server and wait for response ---

  async function sendResultToServer(payload) {
    try {
      const res = await fetch("http://127.0.0.1:5000/api/graph", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload),
      });
      if (!res.ok) {
        console.error("Server responded with", res.status);
        return null;
      }
      return await res.json().catch(() => null);
    } catch (err) {
      console.error("Failed to send graph to server:", err);
      return null;
    }
  }

  // prepare payload (convert Set to Array) and await server acknowledgement
  const payload = { result, listVar: Array.from(allVars) };
  const serverResp = await sendResultToServer(payload);
  console.log("Server response:", serverResp);
  // --- end updated code ---
});

document.getElementById("handleValue").addEventListener("click", async () => {
  const inputs = document.querySelectorAll(".input_value");

  const lstVarableKnown = [];

  inputs.forEach((input) => {
    const id = Number(input.dataset.id);
    const value = Number(input.value.trim());

    // bỏ qua nếu user không nhập gì hoặc nhập NaN
    if (isNaN(value) || input.value.trim() === "") return;

    lstVarableKnown.push({
      id: id,
      name: globalVars[id], // lấy tên biến theo đúng index
      value: value,
    });
  });

  //console.log("lstVarableKnown:", lstVarableKnown);

  async function sendVarableKnownToServer(payload) {
    try {
      const res = await fetch("http://127.0.0.1:5000/api/value-triangle", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload),
      });
      const data = await res.json();

      if (!res.ok) {
        return { ok: false, error: data.message || "Lỗi không xác định" };
      }

      return { ok: true, data };
    } catch (err) {
      console.error("Failed to send graph to server:", err);
      return null;
    }
  }

  // const res = await fetch("http://127.0.0.1:5000/api/value-triangle", {
  //   method: "POST",
  //   headers: { "Content-Type": "application/json" },
  //   body: JSON.stringify(payload),
  // });

  const payload = { List: lstVarableKnown };
  const serverResp = await sendVarableKnownToServer(payload);

  if (!serverResp.ok) {
    alert("lỗi:" + serverResp.error);
    return;
  }
  console.log(serverResp);
  renderActiveList(serverResp.data["List_Active"]);
  renderMatrix(serverResp.data["Matrix"]);

  //console.log("Server respone:", serverResp);
});
