"use strict";

(function (root) {
  root.goldcraftCanRequestGracefulStop = function ({
    tokenPresent,
    serverState,
    pending,
  }) {
    return Boolean(tokenPresent) && serverState === "running" && !pending;
  };
})(typeof window === "undefined" ? globalThis : window);
