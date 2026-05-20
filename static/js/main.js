const csrfToken = () => document.cookie.split("; ").find(row => row.startsWith("csrftoken="))?.split("=")[1] || "";
const notify = message => {
    const stack = document.querySelector(".toast-stack") || document.body.appendChild(Object.assign(document.createElement("div"), { className: "toast-stack" }));
    const toast = Object.assign(document.createElement("div"), { className: "toast", textContent: message });
    stack.appendChild(toast);
    setTimeout(() => toast.remove(), 3000);
};

document.querySelector("[data-theme-toggle]")?.addEventListener("click", () => {
    const next = document.documentElement.dataset.theme === "dark" ? "light" : "dark";
    document.documentElement.dataset.theme = next;
    localStorage.setItem("theme", next);
});
document.documentElement.dataset.theme = localStorage.getItem("theme") || "light";

document.querySelector("[data-nav-toggle]")?.addEventListener("click", () => {
    document.querySelector("[data-nav-links]")?.classList.toggle("open");
});

document.addEventListener("click", async event => {
    const addButton = event.target.closest("[data-add-cart]");
    const wishButton = event.target.closest("[data-wishlist]");
    if (addButton) {
        const response = await fetch(`/cart/add/${addButton.dataset.addCart}/`, { method: "POST", headers: { "X-CSRFToken": csrfToken() } });
        if (response.ok) {
            const data = await response.json();
            document.querySelector("[data-cart-count]").textContent = data.cart_count;
            notify(data.message);
        } else {
            location.href = "/accounts/login/";
        }
    }
    if (wishButton) {
        const response = await fetch(`/wishlist/${wishButton.dataset.wishlist}/toggle/`, { method: "POST", headers: { "X-CSRFToken": csrfToken() } });
        if (response.ok) {
            const data = await response.json();
            wishButton.textContent = data.wishlisted ? "♥" : "♡";
            notify(data.wishlisted ? "Added to wishlist" : "Removed from wishlist");
        } else {
            location.href = "/accounts/login/";
        }
    }
});

document.querySelectorAll("[data-quantity]").forEach(input => {
    input.addEventListener("change", async () => {
        const formData = new FormData();
        formData.append("quantity", input.value);
        const response = await fetch(`/cart/update/${input.dataset.quantity}/`, { method: "POST", headers: { "X-CSRFToken": csrfToken() }, body: formData });
        if (response.ok) {
            const data = await response.json();
            document.querySelector(`[data-line-total="${input.dataset.quantity}"]`).textContent = `₹${data.item_total}`;
            document.querySelector("[data-cart-total]").textContent = `₹${data.cart_total}`;
        }
    });
});

document.querySelectorAll("[data-preview]").forEach(button => {
    button.addEventListener("click", () => {
        const image = document.querySelector("[data-main-image]");
        if (image) image.src = button.dataset.preview;
    });
});

const searchInput = document.querySelector("[data-live-search]");
const searchResults = document.querySelector("[data-search-results]");
let searchTimer;
searchInput?.addEventListener("input", () => {
    clearTimeout(searchTimer);
    searchTimer = setTimeout(async () => {
        const query = searchInput.value.trim();
        if (!query) {
            searchResults.style.display = "none";
            return;
        }
        const response = await fetch(`/search/live/?q=${encodeURIComponent(query)}`);
        const data = await response.json();
        searchResults.innerHTML = data.results.map(item => `<a href="${item.url}">${item.name}<br><small>₹${item.price}</small></a>`).join("");
        searchResults.style.display = data.results.length ? "block" : "none";
    }, 220);
});
