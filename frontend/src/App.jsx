import React, { useState, useEffect } from "react";
import axios from "axios";

const App = () => {
  // State = variables that changs and update the ui
  const [tasks, setTasks] = useState([]); //List of tasks
  const [loading, setLoading] = useState(false); // is ldata loading

  // api url
  const API_URL = "http://localhost:8000/api";

  // function to get tasks form backend

  const fetchTasks = async () => {
    setLoading(true);
    try {
      const response = await axios.get(`${API_URL}/tasks/`);
      setTasks(response.data); //save task to state
    } catch (error) {
      console.error("Error :", error);
    }
    setLoading(false);
  };

  // run fatch tasks when componetsnt load

  useEffect(() => {
    fetchTasks();
  }, []);

  // functin to create new task

const createTask = async (e) => {
  e.preventDefault();

  // Use FormData instead of e.target.title.value
  const formData = new FormData(e.target);
  const title = formData.get("title");
  const description = formData.get("description");

  try {
    await axios.post("http://localhost:8000/api/tasks/", { title, description });
    fetchTasks(); // refresh tasks after adding
  } catch (error) {
    console.error(error);
  }

  e.target.reset();
};


  // function to mark task as done

  const completeTask = async (taskId) => {
    try {
      await axios.patch(`${API_URL}/tasks/${taskId}/complete/`);
      fetchTasks(); // refrecsh list
    } catch (error) {
      console.error("Error:", error);
    }
  };

  return (
    <div className="min-h-screen bg-grya-100 p-8">
      <div className="max-w-6xl max-auto">
        <h1 className="text-4x1 font-bold mb-10 text-center">My Todo App</h1>

        {/* wrapper with flexbo to ma them side by side */}
        <div className="flex flex-col md:flex-row gap-8">
          {/* left side */}
          <div className="bg-white p-6 rounded-lg shadow flex-1">
            <h2 className="text-xl font-bold mb-4">Add new Task</h2>
            <form onSubmit={ createTask }>
              <input
                name="title"
                type="text"
                placeholder="task title"
                className="w-full p-2 border rounded mb-4"
                required
              />

              <textarea
                name="description"
                placeholder="task description"
                className="w-full p-2 border rounded mb-4"
                required
              ></textarea>

              <button
                type="submit"
                className="bg-blue-500 text-white px-4 py-2 rounded hover:bg-blue-600"
              >
                Add Task
              </button>
            </form>
          </div>
          {/* right side task show llist */}
          <div className="bg-white p-6 rounded-lg shadow flex-1 overflow-auto">
            <h2 className="text-xl font-bold mb-4">Tasks (Latest 5)</h2>
            {loading ? (
              <p>Loading</p>
            ) : tasks.length === 0 ? (
              <p>No tasks</p>
            ) : (
              tasks.map((task) => (
                <div
                  key={task.id}
                  className="bg-gray-50 p-4 rounded-lg shadow mb-4"
                >
                  <h3 className="font-bold">{task.title}</h3>
                  <p className="text-gray-600">{task.description}</p>
                  <button
                    onClick={() => completeTask(task.id)}
                    className="mt-2 bg-green-500 text-white px-3 py-1 rounded hover:bg-gray-600"
                  >
                    Done
                  </button>
                </div>
              ))
            )}
          </div>
        </div>
      </div>
    </div>
  );
};

export default App;
