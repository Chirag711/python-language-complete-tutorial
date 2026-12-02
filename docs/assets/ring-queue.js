const demo = document.querySelector("#ring-demo");
const enqueue = demo.querySelector("[data-enqueue]");
const dequeue = demo.querySelector("[data-dequeue]");
const state = demo.querySelector("[data-ring-state]");
const status = demo.querySelector("[data-ring-message]");
const slots = Array(3).fill(null);
let front = 0;
let size = 0;
let nextLetter = 0;

function render() {
    const full = size === slots.length;
    const writeAt = (front + size) % slots.length;
    const fifo = Array.from({ length: size }, (_, offset) => slots[(front + offset) % slots.length]);
    state.textContent = [
        "Slots (0, 1, 2): [" + slots.map(value => value ?? "_").join(", ") + "]",
        "Front index: " + front + " | Next write index: " + (full ? "full" : writeAt) + " | Size: " + size + "/" + slots.length,
        "FIFO order: [" + fifo.join(", ") + "]",
    ].join("\n");
    enqueue.disabled = full;
    dequeue.disabled = size === 0;
    enqueue.textContent = "Enqueue " + String.fromCharCode(65 + nextLetter % 26);
}

enqueue.addEventListener("click", () => {
    const writeAt = (front + size) % slots.length;
    const letter = String.fromCharCode(65 + nextLetter++ % 26);
    slots[writeAt] = letter;
    size += 1;
    render();
    status.textContent = "Enqueued " + letter + " at index " + writeAt + ".";
});
dequeue.addEventListener("click", () => {
    const previous = front;
    const letter = slots[front];
    slots[front] = null;
    front = (front + 1) % slots.length;
    size -= 1;
    render();
    status.textContent = "Dequeued " + letter + " from index " + previous + ".";
});
render();
