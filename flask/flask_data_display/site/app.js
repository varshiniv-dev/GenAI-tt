"use strict";

const people = [
  { name: "Alice", age: 30, city: "New York" },
  { name: "Bob", age: 25, city: "Los Angeles" },
  { name: "Charlie", age: 35, city: "Chicago" }
];

const tableBody = document.querySelector("#people-table");
const searchInput = document.querySelector("#search-input");
const cityFilter = document.querySelector("#city-filter");
const emptyState = document.querySelector("#empty-state");
const resultsCount = document.querySelector("#results-count");
let sortKey = "name";
let sortDirection = 1;

function initials(name) {
  return name.trim().split(/\s+/).slice(0, 2).map((part) => part[0]).join("").toUpperCase();
}

function visiblePeople() {
  const query = searchInput.value.trim().toLocaleLowerCase();
  const city = cityFilter.value;

  return people
    .filter((person) => {
      const matchesQuery = `${person.name} ${person.age} ${person.city}`.toLocaleLowerCase().includes(query);
      return matchesQuery && (!city || person.city === city);
    })
    .sort((left, right) => {
      const a = left[sortKey];
      const b = right[sortKey];
      return (typeof a === "number" ? a - b : a.localeCompare(b)) * sortDirection;
    });
}

function renderPeople() {
  const filteredPeople = visiblePeople();
  tableBody.replaceChildren();

  for (const person of filteredPeople) {
    const row = document.createElement("tr");
    const nameCell = document.createElement("td");
    const name = document.createElement("span");
    const avatar = document.createElement("span");
    const ageCell = document.createElement("td");
    const age = document.createElement("span");
    const cityCell = document.createElement("td");
    const city = document.createElement("span");
    const cityDot = document.createElement("span");
    const initialsCell = document.createElement("td");

    name.className = "person-name";
    avatar.className = "avatar";
    avatar.setAttribute("aria-hidden", "true");
    avatar.textContent = initials(person.name);
    name.append(avatar, document.createTextNode(person.name));
    nameCell.append(name);

    age.className = "age-pill";
    age.textContent = String(person.age);
    ageCell.append(age);

    city.className = "city-label";
    cityDot.className = "city-dot";
    cityDot.setAttribute("aria-hidden", "true");
    city.append(cityDot, document.createTextNode(person.city));
    cityCell.append(city);

    row.append(nameCell, ageCell, cityCell, initialsCell);
    tableBody.append(row);
  }

  emptyState.hidden = filteredPeople.length !== 0;
  resultsCount.textContent = `Showing ${filteredPeople.length} ${filteredPeople.length === 1 ? "person" : "people"}`;
}

function initializeDashboard() {
  const averageAge = people.reduce((sum, person) => sum + person.age, 0) / people.length;
  document.querySelector("#people-count").textContent = String(people.length).padStart(2, "0");
  document.querySelector("#city-count").textContent = String(new Set(people.map((person) => person.city)).size).padStart(2, "0");
  document.querySelector("#average-age").textContent = String(Math.round(averageAge));

  const cities = [...new Set(people.map((person) => person.city))].sort((a, b) => a.localeCompare(b));
  for (const city of cities) {
    const option = document.createElement("option");
    option.value = city;
    option.textContent = city;
    cityFilter.append(option);
  }

  searchInput.addEventListener("input", renderPeople);
  cityFilter.addEventListener("change", renderPeople);
  document.querySelectorAll(".sort-button").forEach((button) => {
    button.addEventListener("click", () => {
      const requestedKey = button.dataset.sort;
      sortDirection = sortKey === requestedKey ? -sortDirection : 1;
      sortKey = requestedKey;
      renderPeople();
    });
  });
  document.addEventListener("keydown", (event) => {
    if ((event.metaKey || event.ctrlKey) && event.key.toLowerCase() === "k") {
      event.preventDefault();
      searchInput.focus();
    }
  });

  renderPeople();
}

initializeDashboard();
