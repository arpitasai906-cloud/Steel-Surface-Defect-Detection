import React, { useState } from 'react';
import axios from 'axios';

function App() {

  const [file, setFile] = useState(null);
  const [result, setResult] = useState("");

  const handleFileChange = (e) => {
    setFile(e.target.files[0]);
  };

  const handleUpload = async () => {

    const formData = new FormData();

    formData.append('file', file);

    try {

      const response = await axios.post(
        'http://127.0.0.1:5000/predict',
        formData
      );

      setResult(response.data.defect);

    } catch (error) {

      console.error(error);

      alert("Error uploading image");

    }
  };

  return (
    <div style={{ padding: "40px" }}>

      <h1>Steel Defect Detection</h1>

      <input type="file" onChange={handleFileChange} />

      <br /><br />

      <button onClick={handleUpload}>
        Predict Defect
      </button>

      <h2>
        Prediction: {result}
      </h2>

    </div>
  );
}

export default App;