async function login() {
    const username = document.getElementById("username").value;
    const password = document.getElementById("password").value;

    try {
        const response = await fetch("/login", {
            method: "POST",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify({username, password})
        });

        const data = await response.json();
        document.getElementById("result").innerText = data.message;
    } catch (error) {
        document.getElementById("result").innerText = "Login failed";
    }
}

async function addBook() {
    const title = document.getElementById("title").value;
    const author = document.getElementById("author").value;

    try {
        const response = await fetch("/books", {
            method: "POST",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify({title, author})
        });

        const data = await response.json();
        document.getElementById("result").innerText = data.message;
    } catch (error) {
        document.getElementById("result").innerText = "Unable to add book";
    }
}

async function getBooks() {
    try {
        const response = await fetch("/books");
        const books = await response.json();

        document.getElementById("result").innerHTML =
            books.map(book => `<p>${book[1]} - ${book[2]}</p>`).join("");
    } catch (error) {
        document.getElementById("result").innerText = "Unable to load books";
    }
}
