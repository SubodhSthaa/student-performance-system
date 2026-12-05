// Project-wide JavaScript helpers.
// Empty for now; populated in later modules (dashboard charts, form checks).
(function () {
    "use strict";
    // Auto-dismiss bootstrap alerts after 4 seconds
    document.querySelectorAll(".alert-dismissible").forEach(function (el) {
        setTimeout(function () {
            if (el && el.classList.contains("show")) {
                el.classList.remove("show");
            }
        }, 4000);
    });
})();