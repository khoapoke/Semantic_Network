import { getRectangleEdgePoint, getNodeEdge, drag } from "./d3helpers.js";

// Store references for animation
let graphElements = {
  svg: null,
  nodes: [],
  links: [],
  nodeVar: null,
  nodeFormula: null,
  linkElements: null,
  simulation: null
};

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

  // Define gradient for animated links
  const defs = svg.append("defs");
  
  defs.append("marker")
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

  // Arrow for active links
  defs.append("marker")
    .attr("id", "arrowhead-active")
    .attr("viewBox", "0 -5 10 10")
    .attr("refX", 10)
    .attr("refY", 0)
    .attr("markerWidth", 6)
    .attr("markerHeight", 6)
    .attr("orient", "auto")
    .append("path")
    .attr("d", "M0,-5L10,0L0,5")
    .attr("fill", "#f59e0b");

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

  const linkGroup = svg.append("g").attr("class", "links");
  
  const link = linkGroup
    .selectAll("line")
    .data(links)
    .join("line")
    .attr("stroke", "#999")
    .attr("stroke-width", 1.5)
    .attr("marker-end", "url(#arrowhead)")
    .attr("class", "graph-link");

  const nodeVar = svg
    .append("g")
    .attr("class", "var-nodes")
    .selectAll("circle")
    .data(nodes.filter((d) => d.type === "var"))
    .join("circle")
    .attr("r", 18)
    .attr("fill", "#4f46e5")
    .attr("class", "node-var")
    .attr("data-id", d => d.id)
    .call(drag(simulation));

  const nodeFormula = svg
    .append("g")
    .attr("class", "formula-nodes")
    .selectAll("rect")
    .data(nodes.filter((d) => d.type === "formula"))
    .join("rect")
    .attr("width", 120)
    .attr("height", 40)
    .attr("x", -60)
    .attr("y", -20)
    .attr("rx", 8)
    .attr("fill", "#10b981")
    .attr("class", "node-formula")
    .attr("data-id", d => d.id)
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

  // Store references for animation
  graphElements = {
    svg,
    nodes,
    links,
    nodeVar,
    nodeFormula,
    linkElements: link,
    simulation
  };
}

// Animation function to show propagation from known variables
export function animateActivation(knownVars, activationList) {
  if (!graphElements.svg) return;
  
  const { svg, nodes, links, nodeVar, nodeFormula, linkElements } = graphElements;
  
  // Reset all nodes and links to default state
  resetGraphStyles();
  
  // Color known variables (input by user)
  const knownVarNames = knownVars.map(v => v.name);
  
  // Highlight known variables with orange color
  nodeVar
    .filter(d => knownVarNames.includes(d.id))
    .transition()
    .duration(500)
    .attr("fill", "#f59e0b") // Amber color for known vars
    .attr("r", 22); // Slightly larger
  
  // Add glow effect to known variables
  nodeVar
    .filter(d => knownVarNames.includes(d.id))
    .style("filter", "drop-shadow(0 0 8px #f59e0b)");
  
  // Animate propagation step by step
  let delay = 800;
  const animatedVars = new Set(knownVarNames);
  const animatedFormulas = new Set();
  
  activationList.forEach((activation, index) => {
    const formulaId = `r${activation.NameFormula}`;
    const activatedVar = activation.VarActive;
    
    // Step 1: Highlight links from known vars to formula
    setTimeout(() => {
      // Find links going to this formula from known variables
      linkElements
        .filter(d => {
          return d.target.id === formulaId && animatedVars.has(d.source.id);
        })
        .transition()
        .duration(400)
        .attr("stroke", "#f59e0b")
        .attr("stroke-width", 3)
        .attr("marker-end", "url(#arrowhead-active)");
        
      // Animate pulse effect on link
      linkElements
        .filter(d => d.target.id === formulaId && animatedVars.has(d.source.id))
        .each(function() {
          animateLinkPulse(d3.select(this));
        });
        
    }, delay);
    
    // Step 2: Highlight formula node
    setTimeout(() => {
      nodeFormula
        .filter(d => d.id === formulaId)
        .transition()
        .duration(400)
        .attr("fill", "#f59e0b")
        .style("filter", "drop-shadow(0 0 10px #f59e0b)");
      
      animatedFormulas.add(formulaId);
    }, delay + 500);
    
    // Step 3: Highlight activated variable
    setTimeout(() => {
      nodeVar
        .filter(d => d.id === activatedVar)
        .transition()
        .duration(400)
        .attr("fill", "#22c55e") // Green for newly activated
        .attr("r", 22)
        .style("filter", "drop-shadow(0 0 8px #22c55e)");
      
      // Mark link from formula to this var (if exists)
      linkElements
        .filter(d => d.source.id === activatedVar && d.target.id === formulaId)
        .transition()
        .duration(400)
        .attr("stroke", "#22c55e")
        .attr("stroke-width", 3);
      
      animatedVars.add(activatedVar);
    }, delay + 1000);
    
    delay += 1500; // Time between each activation step
  });
  
  // Return total animation duration
  return delay;
}

// Animate pulse effect on a link
function animateLinkPulse(linkElement) {
  const originalWidth = 3;
  
  linkElement
    .transition()
    .duration(200)
    .attr("stroke-width", 5)
    .transition()
    .duration(200)
    .attr("stroke-width", originalWidth)
    .transition()
    .duration(200)
    .attr("stroke-width", 5)
    .transition()
    .duration(200)
    .attr("stroke-width", originalWidth);
}

// Reset graph to default styles
export function resetGraphStyles() {
  if (!graphElements.svg) return;
  
  const { nodeVar, nodeFormula, linkElements } = graphElements;
  
  // Reset variable nodes
  nodeVar
    .transition()
    .duration(300)
    .attr("fill", "#4f46e5")
    .attr("r", 18)
    .style("filter", null);
  
  // Reset formula nodes
  nodeFormula
    .transition()
    .duration(300)
    .attr("fill", "#10b981")
    .style("filter", null);
  
  // Reset links
  linkElements
    .transition()
    .duration(300)
    .attr("stroke", "#999")
    .attr("stroke-width", 1.5)
    .attr("marker-end", "url(#arrowhead)");
}

// Highlight specific variables without animation
export function highlightKnownVariables(varNames) {
  if (!graphElements.nodeVar) return;
  
  graphElements.nodeVar
    .filter(d => varNames.includes(d.id))
    .attr("fill", "#f59e0b")
    .attr("r", 20)
    .style("filter", "drop-shadow(0 0 6px #f59e0b)");
}
