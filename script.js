// Registration Form
document.getElementById("registerForm")?.addEventListener("submit", registerUser);

async function registerUser(event) {
    event.preventDefault();

    const name = document.getElementById("name").value;
    const email = document.getElementById("email").value;
    const password = document.getElementById("password").value;

    try {
        const response = await fetch("/register", {
            method: "POST",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify({name, email, password})
        });

        const data = await response.json();
        document.getElementById("result").innerText = data.message;
    } catch (error) {
        document.getElementById("result").innerText = "Registration failed";
    }
}

// Login Form
document.getElementById("loginForm")?.addEventListener("submit", loginUser);

async function loginUser(event) {
    event.preventDefault();

    const email = document.getElementById("email").value;
    const password = document.getElementById("password").value;

    try {
        const response = await fetch("/login", {
            method: "POST",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify({email, password})
        });

        const data = await response.json();
        document.getElementById("result").innerText = data.message;
    } catch (error) {
        document.getElementById("result").innerText = "Login failed";
    }
}

// Get All Books
async function getBooks() {
    try {
        const response = await fetch("/books");
        const data = await response.json();

        document.getElementById("result").innerText =
            JSON.stringify(data, null, 2);
    } catch (error) {
        document.getElementById("result").innerText =
            "Unable to load books";
    }
}
