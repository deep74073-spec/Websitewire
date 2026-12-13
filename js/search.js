const categories = [
  {name:"Adult Dating",url:"/categories/dating.html",keywords:"dating relationships"},
  {name:"Live Platforms",url:"/categories/live.html",keywords:"live streaming creator"},
  {name:"Adult Information",url:"/categories/education.html",keywords:"education consent"},
  {name:"Privacy and Safety",url:"/categories/privacy.html",keywords:"privacy security safety"},
  {name:"Platform Reviews",url:"/categories/reviews.html",keywords:"reviews comparison"},
  {name:"Global Platforms",url:"/categories/international.html",keywords:"international worldwide global"},
  {name:"United States",url:"/countries/usa/",keywords:"usa america"},
  {name:"United Kingdom",url:"/countries/uk/",keywords:"uk britain"},
  {name:"India",url:"/countries/india/",keywords:"india indian"},
  {name:"Japan",url:"/countries/japan/",keywords:"japan japanese"},
  {name:"Germany",url:"/countries/germany/",keywords:"germany german"},
  {name:"Canada",url:"/countries/canada/",keywords:"canada canadian"},
  {name:"Australia",url:"/countries/australia/",keywords:"australia australian"},
  {name:"France",url:"/countries/france/",keywords:"france french"}
];

const form = document.getElementById("search-form");
const query = document.getElementById("query");
const results = document.getElementById("results");

async function search() {
  const term = query.value.trim().toLowerCase();
  results.replaceChildren();

  if (!term) {
    results.textContent = "Enter a website, country or category.";
    return;
  }

  const matches = categories.filter(item =>
    (item.name + " " + item.keywords).toLowerCase().includes(term)
  );

  try {
    const response = await fetch("/data/platforms.json");
    if (!response.ok) throw new Error("Database unavailable");

    const database = await response.json();

    database.platforms.forEach(platform => {
      const searchable = [
        platform.name,
        platform.country,
        platform.category,
        platform.description
      ].join(" ").toLowerCase();

      if (searchable.includes(term)) {
        matches.push({
          name: platform.name,
          url: platform.url,
          keywords: ""
        });
      }
    });
  } catch (error) {
    console.error("Platform database could not load:", error);
  }

  if (!matches.length) {
    results.textContent = "No matching results found.";
    return;
  }

  matches.forEach(item => {
    const link = document.createElement("a");
    link.href = item.url;
    link.textContent = item.name;
    link.style.display = "block";
    link.style.padding = "15px";
    results.appendChild(link);
  });
}

form.addEventListener("submit", event => {
  event.preventDefault();
  search();
});

const params = new URLSearchParams(location.search);
query.value = params.get("q") || "";
if (query.value) search();
