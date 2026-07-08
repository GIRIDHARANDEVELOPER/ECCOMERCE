    // Add Product To Cart
    function addToCart(name, price, details)
    {
        let cart =
        JSON.parse(localStorage.getItem("cart")) || [];

        let product = {
            name: name,
            price: price,
            details: details,
            quantity: 1
        };

        cart.push(product);

        localStorage.setItem(
            "cart",
            JSON.stringify(cart)
        );

        let msg = document.createElement("div");

        msg.innerHTML = "✅ Added to Cart";

        msg.style.position = "fixed";
        msg.style.top = "20px";
        msg.style.right = "20px";
        msg.style.background = "green";
        msg.style.color = "white";
        msg.style.padding = "10px 20px";
        msg.style.borderRadius = "5px";

        document.body.appendChild(msg);

        setTimeout(() => {
            msg.remove();
        }, 2000);
    }

    // Open Details Page
    function details(page)
    {
        window.location.href = "/" + page + "/";
    }

    // Search Function
    document.getElementById("searchBox")
    .addEventListener("keyup", function () {

        let searchValue =
        this.value.toLowerCase();

        let cards =
        document.querySelectorAll(".card");

        cards.forEach(card => {

            let productName =
            card.querySelector("h3")
            .innerText
            .toLowerCase();

            if(productName.includes(searchValue))
            {
                card.style.display = "block";
            }
            else
            {
                card.style.display = "none";
            }

        });

    });