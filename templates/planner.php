document.addEventListener("DOMContentLoaded", function () {

    const button = document.getElementById("plan-route");

    button.addEventListener("click", function () {

        const city = document.getElementById("departure-city").value;

        fetch("http://127.0.0.1:5000/api/plan-trip", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({

                city: city,

                hotel_lat: document.getElementById("hotel-latitude").value,

                hotel_lng: document.getElementById("hotel-longitude").value

            })

        })

        .then(response => response.json())

        .then(data => {

            document.getElementById("aitp-result").innerHTML =
                "<pre>" + JSON.stringify(data, null, 2) + "</pre>";

        })

        .catch(error => {

            console.log(error);

        });

    });

});