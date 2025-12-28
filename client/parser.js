export function parseFormulas(input) {
  const formulas = input
    .split("\n")
    .map((s) => s.trim())
    .filter(Boolean);

  const blackList = new Set([
    "sin",
    "cos",
    "tan",
    "sqrt",
    "abs",
    "log",
    "ln",
    "exp",
    "pow",
    "max",
    "min",
    "pi",
    "e",
    "atan",
    "asin",
    "acos",
    "floor",
    "ceil",
  ]);

  const identRegex = /[\p{L}_][\p{L}\d_]*/gu;

  const result = {};
  const allVars = new Set();

  formulas.forEach((formula, idx) => {
    const parts = formula.split("=");
    if (parts.length < 2) return;
    const left = parts[0].trim();
    const right = parts.slice(1).join("=").trim();

    const ruleName = "r" + (idx + 1);
    const leftTokens = Array.from(left.matchAll(identRegex), (m) => m[0]);
    const rightTokens = Array.from(right.matchAll(identRegex), (m) => m[0]);

    const varsSet = new Set();

    function pushIfVar(tok) {
      if (!tok) return;
      const lower = tok.toLowerCase();
      if (/^\d+$/.test(tok)) return;
      if (blackList.has(lower)) return;
      varsSet.add(tok);
      allVars.add(tok);
    }

    leftTokens.forEach(pushIfVar);
    rightTokens.forEach(pushIfVar);

    result[ruleName] = { Calcu: formula, List: Array.from(varsSet) };
  });

  return { result, allVars };
}
