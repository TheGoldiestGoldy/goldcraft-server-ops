"use strict";

(function (root) {
  root.goldcraftCreateStopGate = function () {
    let pending = false;

    function canRequest({ tokenPresent, serverState }) {
      return Boolean(tokenPresent) && serverState === "running" && !pending;
    }

    return {
      canRequest,
      begin(input) {
        if (!canRequest(input)) return false;
        pending = true;
        return true;
      },
      finish() {
        pending = false;
      },
      isPending() {
        return pending;
      },
    };
  };
})(typeof window === "undefined" ? globalThis : window);
