const categories = [
  {name:"Dating Platforms",url:"/categories/dating.html",keywords:"dating relationships"},
  {name:"Live Entertainment",url:"/categories/live.html",keywords:"live entertainment"},
  {name:"Adult Education",url:"/categories/education.html",keywords:"education consent relationships"},
  {name:"Privacy and Safety",url:"/categories/privacy.html",keywords:"privacy safety security"},
  {name:"Platform Reviews",url:"/categories/reviews.html",keywords:"reviews comparison"},
  {name:"International Platforms",url:"/categories/international.html",keywords:"international worldwide global"}
];

const form = document.getElementById("search-form");
const query = document.getElementById("query");
const results = document.getElementById("results");

function search() {
  const term = query.value.trim().toLowerCase();
  results.replaceChildren();

  const matches = categories.filter(item =>
    (item.name + " " + item.keywords).toLowerCase().includes(term)
  );

  if (!term) {
    results.textContent = "Enter a search term.";
    return;
  }

  if (!matches.length) {
    results.textContent = "No matching categories found.";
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
