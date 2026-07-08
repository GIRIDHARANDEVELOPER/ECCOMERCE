function saveProfile()
        {
            localStorage.setItem(
                "name",
                document.getElementById("name").value
            );

            localStorage.setItem(
                "email",
                document.getElementById("email").value
            );

            localStorage.setItem(
                "phone",
                document.getElementById("phone").value
            );

            localStorage.setItem(
                "address",
                document.getElementById("address").value
            );

            alert("Profile Saved Successfully!");
        }

        function loadProfile()
        {
            document.getElementById("name").value =
            localStorage.getItem("name") || "";

            document.getElementById("email").value =
            localStorage.getItem("email") || "";

            document.getElementById("phone").value =
            localStorage.getItem("phone") || "";

            document.getElementById("address").value =
            localStorage.getItem("address") || "";
        }