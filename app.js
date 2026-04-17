import React, { useEffect, useState } from "react";
import axios from "axios";
import StudentForm from "./components/StudentForm";
import StudentList from "./components/StudentList";

const API = "http://127.0.0.1:5000/students";

function App() {
  const [students, setStudents] = useState([]);
  const [editingStudent, setEditingStudent] = useState(null);

  // fetch students
  const fetchStudents = async () => {
    const res = await axios.get(API);
    setStudents(res.data);
  };

  useEffect(() => {
    fetchStudents();
  }, []);

  // add or update
  const handleSubmit = async (student) => {
    if (editingStudent) {
      await axios.put(`${API}/${editingStudent.id}`, student);
      setEditingStudent(null);
    } else {
      await axios.post(API, student);
    }
    fetchStudents();
  };

  // delete
  const handleDelete = async (id) => {
    await axios.delete(`${API}/${id}`);
    fetchStudents();
  };

  return (
    <div style={{ padding: "20px" }}>
      <h2>Student Records</h2>

      <StudentForm
        onSubmit={handleSubmit}
        editingStudent={editingStudent}
      />

      <StudentList
        students={students}
        onEdit={setEditingStudent}
        onDelete={handleDelete}
      />
    </div>
  );
}

export default App;