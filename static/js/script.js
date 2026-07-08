

    function searchCategory()
    {
        let search =
        document.getElementById("searchBox")
        .value.toLowerCase();

        if(search=="mobile" || search=="mobiles")
        {
            window.location.href="mobiles.html";
        }
        else if(search=="laptop" || search=="laptops")
        {
            window.location.href="laptops.html";
        }
        else if(search=="headphone" || search=="headphones")
        {
            window.location.href="headphones.html";
        }
        else
        {
            alert("Category Not Found");
        }
    }

    function logout()
    {
        window.location.href="login.html";
    }

