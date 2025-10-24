// TodoList.jsx
// ----------------
// Component to display list of todos

import React from "react";

export default function TodoList({ todos, onDelete, onToggle }) {
  return (
    <ul>
      {todos.map((todo) => (
        <li key={todo.id} style={{ marginBottom: "10px" }}>
          <span
            style={{
              textDecoration: todo.completed ? "line-through" : "none",
              cursor: "pointer"
            }}
            onClick={() => onToggle(todo.id)}
          >
            {todo.title} {todo.completed ? "✅" : "❌"}
          </span>
          <button
            onClick={() => onDelete(todo.id)}
            style={{ marginLeft: "10px" }}
          >
            Delete
          </button>
        </li>
      ))}
    </ul>
  );
}
