function signup()
        {
            let username =
            document.getElementById("username").value;

            let email =
            document.getElementById("email").value;

            let password =
            document.getElementById("password").value;

            let confirmPassword =
            document.getElementById("confirmPassword").value;

            if(username.length <= 4)
            {
                alert("Username must be more than 4 characters");
                return;
            }

            if(password.length <= 4)
            {
                alert("Password must be more than 4 characters");
                return;
            }

            if(password != confirmPassword)
            {
                alert("Passwords do not match");
                return;
            }

            localStorage.setItem("username", username);
            localStorage.setItem("email", email);
            localStorage.setItem("password", password);

            alert("Account Created Successfully!");

            window.location.href = "login.html";
        }