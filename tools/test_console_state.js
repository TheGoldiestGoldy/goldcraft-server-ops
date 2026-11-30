"use strict";

const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");

const context = { window: {} };
const source = fs.readFileSync(path.join(__dirname, "../site/control-state.js"), "utf8");
vm.runInNewContext(source, context);

const gate = context.window.goldcraftCreateStopGate();
assert.equal(typeof gate.canRequest, "function", "state gate must expose canRequest");

const running = { tokenPresent: true, serverState: "running" };
const cases = [
  ["authorized running server", running, true],
  ["missing token", { tokenPresent: false, serverState: "running" }, false],
  ["server stopping", { tokenPresent: true, serverState: "stopping" }, false],
  ["server stopped", { tokenPresent: true, serverState: "stopped" }, false],
  ["unknown server state", { tokenPresent: true, serverState: "unknown" }, false],
];

for (const [label, input, expected] of cases) {
  assert.equal(gate.canRequest(input), expected, label);
}

assert.equal(gate.begin(running), true, "first stop request must acquire the gate");
assert.equal(gate.isPending(), true, "gate must remain pending after begin");
assert.equal(gate.begin(running), false, "second stop request must be rejected");
assert.equal(gate.canRequest(running), false, "pending request blocks another stop");

const locked = { tokenPresent: false, serverState: undefined };
assert.equal(gate.canRequest(locked), false, "authentication lock blocks stop");
assert.equal(gate.isPending(), true, "authentication lock must not clear an in-flight request");

const reauthenticated = { tokenPresent: true, serverState: "running" };
assert.equal(gate.canRequest(reauthenticated), false, "reauthentication cannot clear pending state");
assert.equal(gate.isPending(), true, "pending state survives reauthentication");

gate.finish();
assert.equal(gate.isPending(), false, "settled request releases the gate");
assert.equal(gate.canRequest(reauthenticated), true, "a settled request permits a later stop");

console.log(`Stop gate tests passed (${cases.length} state cases plus pending/auth-lock lifecycle).`);
