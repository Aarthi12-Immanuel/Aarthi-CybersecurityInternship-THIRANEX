function checkPassword() {

    const password = document.getElementById("password").value;

    let strength = 0;
    let feedback = "";

    // Length
    if(password.length >= 8) {
        strength++;
    } else {
        feedback += "Use at least 8 characters.<br>";
    }

    // Uppercase
    if(/[A-Z]/.test(password)) {
        strength++;
    } else {
        feedback += "Add uppercase letters.<br>";
    }

    // Lowercase
    if(/[a-z]/.test(password)) {
        strength++;
    } else {
        feedback += "Add lowercase letters.<br>";
    }

    // Numbers
    if(/[0-9]/.test(password)) {
        strength++;
    } else {
        feedback += "Include numbers.<br>";
    }

    // Special Characters
    if(/[!@#$%^&*]/.test(password)) {
        strength++;
    } else {
        feedback += "Add special characters.<br>";
    }

    const result = document.getElementById("result");
    const bar = document.getElementById("strengthBar");

    // Weak
    if(strength <= 2) {
        result.innerHTML = "Weak Password";
        bar.style.width = "33%";
        bar.style.background = "red";
    }

    // Moderate
    else if(strength <= 4) {
        result.innerHTML = "Moderate Password";
        bar.style.width = "66%";
        bar.style.background = "orange";
    }

    // Strong
    else {
        result.innerHTML = "Strong Password";
        bar.style.width = "100%";
        bar.style.background = "green";
    }

    document.getElementById("suggestion").innerHTML = feedback;
}

/* Show / Hide Password */

function togglePassword() {

    const password = document.getElementById("password");
    const eye = document.getElementById("eye");

    if(password.type === "password") {

        password.type = "text";
        eye.classList.remove("fa-eye");
        eye.classList.add("fa-eye-slash");

    } else {

        password.type = "password";
        eye.classList.remove("fa-eye-slash");
        eye.classList.add("fa-eye");
    }
}