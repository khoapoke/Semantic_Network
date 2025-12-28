import { getRectangleEdgePoint, getNodeEdge, drag } from "./d3helpers.js";

export function drawGraph(svg, result, allVars) {
  const nodes = [];
  const links = [];

  Array.from(allVars).forEach((v) => nodes.push({ id: v, type: "var" }));

  Object.entries(result).forEach(([rule, obj]) => {
    nodes.push({ id: rule, type: "formula", calcu: obj.Calcu });
    obj.List.forEach((v) => {
      if (allVars.has(v)) {
        links.push({ source: v, target: rule });
      }
    });
  });

  const width = 900,
    height = 700;

  svg.attr("viewBox", [0, 0, width, height]);

  svg
    .append("defs")
    .append("marker")
    .attr("id", "arrowhead")
    .attr("viewBox", "0 -5 10 10")
    .attr("refX", 10)
    .attr("refY", 0)
    .attr("markerWidth", 6)
    .attr("markerHeight", 6)
    .attr("orient", "auto")
    .append("path")
    .attr("d", "M0,-5L10,0L0,5")
    .attr("fill", "#888");

  const simulation = d3
    .forceSimulation(nodes)
    .force(
      "link",
      d3
        .forceLink(links)
        .id((d) => d.id)
        .distance(150),
    )
    .force("charge", d3.forceManyBody().strength(-400))
    .force("center", d3.forceCenter(width / 2, height / 2));

  const link = svg
    .append("g")
    .attr("stroke", "#999")
    .attr("stroke-width", 1.5)
    .selectAll("line")
    .data(links)
    .join("line")
    .attr("marker-end", "url(#arrowhead)");

  const nodeVar = svg
    .append("g")
    .selectAll("circle")
    .data(nodes.filter((d) => d.type === "var"))
    .join("circle")
    .attr("r", 18)
    .attr("fill", "#4f46e5")
    .call(drag(simulation));

  const nodeFormula = svg
    .append("g")
    .selectAll("rect")
    .data(nodes.filter((d) => d.type === "formula"))
    .join("rect")
    .attr("width", 120)
    .attr("height", 40)
    .attr("x", -60)
    .attr("y", -20)
    .attr("rx", 8)
    .attr("fill", "#10b981")
    .call(drag(simulation));

  const label = svg
    .append("g")
    .selectAll("text")
    .data(nodes)
    .join("text")
    .attr("text-anchor", "middle")
    .attr("dy", ".35em")
    .attr("fill", "#fff")
    .text((d) => d.id)
    .style("font-weight", "bold")
    .style("pointer-events", "none");

  simulation.on("tick", () => {
    link
      .attr("x1", (d) => getNodeEdge(d.source, d.target).x1)
      .attr("y1", (d) => getNodeEdge(d.source, d.target).y1)
      .attr("x2", (d) => getNodeEdge(d.source, d.target).x2)
      .attr("y2", (d) => getNodeEdge(d.source, d.target).y2);

    nodeVar.attr("cx", (d) => d.x).attr("cy", (d) => d.y);
    nodeFormula.attr("transform", (d) => `translate(${d.x},${d.y})`);
    label.attr("x", (d) => d.x).attr("y", (d) => d.y);
  });
}
