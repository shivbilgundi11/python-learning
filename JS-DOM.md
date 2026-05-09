

---

# 🚀 JavaScript DOM Teaching Roadmap

## 1. What is the DOM?

**Concept:**
The DOM (Document Object Model) represents HTML as a tree of objects that JavaScript can manipulate.

**Example:**

```html
<h1 id="title">Hello</h1>
```

```js
const heading = document.getElementById("title");
console.log(heading);
```

👉 Explain: *HTML → JS object → can modify it*

---

## 2. Selecting Elements

**Concept:** How to access elements from the DOM.

**Methods:**

```js
document.getElementById("id")
document.getElementsByClassName("class")
document.getElementsByTagName("tag")
document.querySelector("css-selector")
document.querySelectorAll("css-selector")
```

**Example:**

```js
const el = document.querySelector(".box");
```

👉 Teach: `querySelector` is most commonly used.

---

## 3. Changing Content

**Concept:** Modify text or HTML inside elements.

```js
el.textContent = "New Text";
el.innerHTML = "<b>Bold Text</b>";
```

👉 Difference:

* `textContent` → plain text
* `innerHTML` → parses HTML

---

## 4. Changing Styles

**Concept:** Modify CSS using JS.

```js
el.style.color = "red";
el.style.backgroundColor = "yellow";
```

👉 Mention: inline styles vs CSS classes

---

## 5. Class Manipulation

**Concept:** Add/remove/toggle classes.

```js
el.classList.add("active");
el.classList.remove("active");
el.classList.toggle("active");
```

👉 This is better than modifying styles directly.

---

## 6. Event Handling

**Concept:** Respond to user actions.

```js
el.addEventListener("click", () => {
  alert("Clicked!");
});
```

👉 Explain:

* click
* input
* submit

---

## 7. Creating & Adding Elements

**Concept:** Dynamically add HTML.

```js
const newDiv = document.createElement("div");
newDiv.textContent = "I am new";

document.body.appendChild(newDiv);
```

👉 Teach DOM construction

---

## 8. Removing Elements

```js
el.remove();
```

---

## 9. Traversing the DOM

**Concept:** Navigate between elements.

```js
el.parentElement
el.children
el.nextElementSibling
el.previousElementSibling
```

---

## 10. Forms & Input Handling

**Concept:** Get user input.

```js
const input = document.querySelector("#name");

input.addEventListener("input", (e) => {
  console.log(e.target.value);
});
```

---

## 11. Mini Project (IMPORTANT for class)

Give them something practical.

### Example: Click Counter

```html
<button id="btn">Click me</button>
<p id="count">0</p>
```

```js
let count = 0;

document.getElementById("btn").addEventListener("click", () => {
  count++;
  document.getElementById("count").textContent = count;
});
```

---

