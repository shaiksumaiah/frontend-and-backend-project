// App.jsx
// ----------------
// Main React component

import { useState, useEffect } from "react";
import { api } from "./api/client";
import TodoList from "./components/TodoList";

function App() {
  const [todos, setTodos] = useState([]);      // Store todos
  const [newTodo, setNewTodo] = useState("");  // Store input value
  const [error, setError] = useState("");      // Store error messages

  // Fetch all todos on component mount
  useEffect(() => {
    api.get("/todos")
      .then((res) => setTodos(res.data))
      .catch(() => setError("Failed to fetch todos"));
  }, []);

  // Add a new todo
  const handleAdd = async () => {
    if (!newTodo.trim()) return; // Ignore empty input
    try {
      const res = await api.post("/todos", { title: newTodo });
      setTodos([...todos, res.data]); // Update state
      setNewTodo("");                 // Clear input
    } catch {
      setError("Failed to add todo");
    }
  };

  // Delete a todo
  const handleDelete = async (id) => {
    try {
      await api.delete(`/todos/${id}`);
      setTodos(todos.filter((todo) => todo.id !== id));
    } catch {
      setError("Failed to delete todo");
    }
  };

  // Toggle todo completion
  const handleToggle = async (id) => {
    try {
      const todo = todos.find((t) => t.id === id);
      const res = await api.put(`/todos/${id}`, {
        title: todo.title,
        completed: !todo.completed
      });
      setTodos(todos.map((t) => (t.id === id ? res.data : t)));
    } catch {
      setError("Failed to update todo");
    }
  };

  return (
    <div style={{ padding: "20px", maxWidth: "500px", margin: "0 auto" }}>
      <h1>Todo List</h1>
      {error && <p style={{ color: "red" }}>{error}</p>}
      <input
        value={newTodo}
        onChange={(e) => setNewTodo(e.target.value)}
        placeholder="Enter a new todo"
        style={{ padding: "5px", width: "70%" }}
      />
      <button onClick={handleAdd} style={{ padding: "5px 10px", marginLeft: "5px" }}>
        Add
      </button>
      <TodoList todos={todos} onDelete={handleDelete} onToggle={handleToggle} />
    </div>
  );
}

export default App;
