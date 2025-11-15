\
const menuBtn = document.getElementById("menu-btn");
const navLinks = document.getElementById("nav-links");
if (menuBtn && navLinks) {
  const menuBtnIcon = menuBtn.querySelector("i");

  menuBtn.addEventListener("click", (e) => {
    navLinks.classList.toggle("open");

    const isOpen = navLinks.classList.contains("open");
    menuBtnIcon.setAttribute("class", isOpen ? "ri-close-line" : "ri-menu-line");
  });

  navLinks.addEventListener("click", (e) => {
    navLinks.classList.remove("open");
    menuBtnIcon.setAttribute("class", "ri-menu-line");
  });
}

const scrollRevealOption = {
  distance: "50px",
  origin: "bottom",
  duration: 1000,
};

if (window.ScrollReveal) {
  // header container
  ScrollReveal().reveal(".header__container .section__subheader", { ...scrollRevealOption });
  ScrollReveal().reveal(".header__container h1", { ...scrollRevealOption, delay: 500 });
  ScrollReveal().reveal(".header__container .btn", { ...scrollRevealOption, delay: 1000 });

  // room container
  ScrollReveal().reveal(".room__card", { ...scrollRevealOption, interval: 200 });

  // feature container
  ScrollReveal().reveal(".feature__card", { ...scrollRevealOption, interval: 200 });

  // news container
  ScrollReveal().reveal(".news__card", { ...scrollRevealOption, interval: 200 });
}

// Fetch recommendations when #recommended-rooms exists
document.addEventListener("DOMContentLoaded", () => {
  const container = document.getElementById("recommended-rooms");
  if (!container) return;

  fetch("/api/recommend")
    .then((res) => res.json())
    .then((data) => {
      container.innerHTML = "";
      data.forEach((room) => {
        container.innerHTML += `
          <div class="room__card">
            <img src="/static/${room.image}" alt="room" />
            <div class="room__card__details">
              <div>
                <h4>${room.name}</h4>
                <p>${room.description}</p>
                <small>City: ${room.city} | Type: ${room.type} | Rating: ${room.rating}</small>
              </div>
              <h3>Rs.${room.price}<span>/night</span></h3>
            </div>
          </div>
        `;
      });
      if (data.length === 0) container.innerHTML = "<p>No recommendations yet.</p>";
    })
    .catch((err) => {
      console.error(err);
      container.innerHTML = "<p>Unable to load recommendations right now.</p>";
    });
});
