// instrumented copy of independent_check.js: adds per-check timing and an
// early stop marker; used only for debugging check runtime.
const fs = require("fs");
const path = require("path");

let src = fs.readFileSync(path.join(__dirname, "independent_check.js"), "utf8");
src = src.replace(/^#!.*\n/, "");
// drop the trailing long-run block
src = src.replace(/const out = \{\};\ncheck\("A-H_done"[\s\S]*$/, "");
// add timing to check()
src = src.replace(
  /function check\(name, obj\) \{/,
  'function check(name, obj) { console.log("T+" + (Date.now() - globalThis.__t0) + "ms " + name);'
);
src =
  "globalThis.__t0 = Date.now();\n" +
  src +
  '\nconsole.log("ALL CHECKS DONE in " + (Date.now() - globalThis.__t0) + "ms");';
fs.writeFileSync("/home/work/.openclaw/workspace/.openclaw/tmp/check_instr.js", src);
console.log("instrumented written");
