 function validateAddress()
    {
        let name =
        document.getElementById("name").value.trim();

        let mobile =
        document.getElementById("mobile").value.trim();

        let address =
        document.getElementById("address").value.trim();

        let city =
        document.getElementById("city").value.trim();

        let state =
        document.getElementById("state").value.trim();

        let pincode =
        document.getElementById("pincode").value.trim();

        if(
            name === "" ||
            mobile === "" ||
            address === "" ||
            city === "" ||
            state === "" ||
            pincode === ""
        )
        {
            alert("Please fill all address details");
            return false;
        }

        if(mobile.length !== 10)
        {
            alert("Enter a valid 10-digit mobile number");
            return false;
        }

        if(pincode.length !== 6)
        {
            alert("Enter a valid 6-digit pincode");
            return false;
        }

        localStorage.setItem("customerName", name);
        localStorage.setItem("customerMobile", mobile);
        localStorage.setItem("customerAddress", address);
        localStorage.setItem("customerCity", city);
        localStorage.setItem("customerState", state);
        localStorage.setItem("customerPincode", pincode);

        window.location.href = "payment.html";
    }
