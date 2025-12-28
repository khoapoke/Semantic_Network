export function getRectangleEdgePoint(cx, cy, width, height, angle) {
  const cos = Math.cos(angle);
  const sin = Math.sin(angle);
  const w = width / 2;
  const h = height / 2;

  let x, y;

  if (Math.abs(cos) < 0.0001) {
    x = cx;
    y = cy + (sin > 0 ? h : -h);
  } else if (Math.abs(sin) < 0.0001) {
    x = cx + (cos > 0 ? w : -w);
    y = cy;
  } else {
    const tx = w / Math.abs(cos);
    const ty = h / Math.abs(sin);

    if (tx < ty) {
      x = cx + (cos > 0 ? w : -w);
      y = cy + ((cos > 0 ? w : -w) * sin) / cos;
    } else {
      y = cy + (sin > 0 ? h : -h);
      x = cx + ((sin > 0 ? h : -h) * cos) / sin;
    }
  }

  return { x, y };
}

export function getNodeEdge(source, target) {
  const dx = target.x - source.x;
  const dy = target.y - source.y;
  const angle = Math.atan2(dy, dx);

  let x1, y1;
  if (source.type === "var") {
    const rSource = 18;
    x1 = source.x + rSource * Math.cos(angle);
    y1 = source.y + rSource * Math.sin(angle);
  } else {
    const w = 120,
      h = 40;
    const edgePoint = getRectangleEdgePoint(source.x, source.y, w, h, angle);
    x1 = edgePoint.x;
    y1 = edgePoint.y;
  }

  let x2, y2;
  if (target.type === "var") {
    const rTarget = 18;
    x2 = target.x - rTarget * Math.cos(angle);
    y2 = target.y - rTarget * Math.sin(angle);
  } else {
    const w = 120,
      h = 40;
    const edgePoint = getRectangleEdgePoint(
      target.x,
      target.y,
      w,
      h,
      angle + Math.PI,
    );
    x2 = edgePoint.x;
    y2 = edgePoint.y;
  }

  return { x1, y1, x2, y2 };
}

export function drag(simulation) {
  function dragstarted(event, d) {
    if (!event.active) simulation.alphaTarget(0.3).restart();
    d.fx = d.x;
    d.fy = d.y;
  }
  function dragged(event, d) {
    d.fx = event.x;
    d.fy = event.y;
  }
  function dragended(event, d) {
    if (!event.active) simulation.alphaTarget(0);
    d.fx = null;
    d.fy = null;
  }
  return d3
    .drag()
    .on("start", dragstarted)
    .on("drag", dragged)
    .on("end", dragended);
}
