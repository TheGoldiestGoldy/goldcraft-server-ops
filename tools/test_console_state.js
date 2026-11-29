"use strict";

const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");

const context = { window: {} };
const source = fs.readFileSync(path.join(__dirname, "../site/control-state.js"), "utf8");
vm.runInNewContext(source, context);

const canStop = context.window.goldcraftCanRequestGracefulStop;
assert.equal(typeof canStop, "function", "state helper must be exposed");

const cases = [
  ["authorized running server", { tokenPresent: true, serverState: "running", pending: false }, true],
  ["missing token", { tokenPresent: false, serverState: "running", pending: false }, false],
  ["server stopping", { tokenPresent: true, serverState: "stopping", pending: false }, false],
  ["server stopped", { tokenPresent: true, serverState: "stopped", pending: false }, false],
  ["stop request already pending", { tokenPresent: true, serverState: "running", pending: true }, false],
  ["unknown server state", { tokenPresent: true, serverState: "unknown", pending: false }, false],
];

for (const [label, input, expected] of cases) {
  assert.equal(canStop(input), expected, label);
}

console.log(`Console stop-state tests passed (${cases.length} cases).`);
