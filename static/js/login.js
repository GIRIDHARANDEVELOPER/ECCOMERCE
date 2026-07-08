function login()
        {
            let username =
            document.getElementById("username").value;

            let password =
            document.getElementById("password").value;

            let savedUsername =
            localStorage.getItem("username");

            let savedPassword =
            localStorage.getItem("password");

            if(username == "")
            {
                alert("Enter Username");
                return;
            }

            if(password == "")
            {
                alert("Enter Password");
                return;
            }

            if(username == savedUsername &&
               password == savedPassword)
            {
                alert("Login Successful!");

                window.location.href = "index.html";
            }
            else
            {
                alert("Invalid Username or Password");
            }
        }