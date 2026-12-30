function toggleAccount() {
    document.getElementById("accountDropdown")
        .classList.toggle("show");
}
document.addEventListener("DOMContentLoaded", function () {

    const passwordInputs = document.querySelectorAll(
        'input[type="password"]'
    );

    passwordInputs.forEach(function (input) {

        const wrapper = document.createElement("div");
        wrapper.className = "password-wrapper";

        input.parentNode.insertBefore(wrapper, input);
        wrapper.appendChild(input);

        const eye = document.createElement("button");
        eye.type = "button";
        eye.className = "password-eye";
        eye.textContent = "👁";
        eye.title = "Show password";

        wrapper.appendChild(eye);

        eye.addEventListener("click", function () {

            if (input.type === "password") {
                input.type = "text";
                eye.textContent = "🙈";
                eye.title = "Hide password";
            } else {
                input.type = "password";
                eye.textContent = "👁";
                eye.title = "Show password";
            }

        });

    });

});