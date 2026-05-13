function toggleTheme(){

    let body = document.body;

    if(body.classList.contains("dark-mode")){

        body.classList.remove("dark-mode");
        body.classList.add("light-mode");

        localStorage.setItem("theme","light");

    }

    else{

        body.classList.remove("light-mode");
        body.classList.add("dark-mode");

        localStorage.setItem("theme","dark");

    }
}

window.onload = function(){

    let savedTheme = localStorage.getItem("theme");

    if(savedTheme == "light"){

        document.body.classList.add("light-mode");

    }

    else{

        document.body.classList.add("dark-mode");

    }
}