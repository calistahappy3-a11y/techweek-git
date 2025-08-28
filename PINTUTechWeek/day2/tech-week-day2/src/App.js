import { useState } from 'react';
import logo from './logo.svg';
import './App.css';


function TaskComponent(props) {

  return (
    <div>
      <h1> {props.name} </h1>
      <button> Vote </button>
    </div>
  )
}


function App() {
  const [number, setNumber] = useState(1)

  const changeNumber = () => {
    setNumber(number + 1);
  }

  const element = (
    <>
      <h1> Hello World!</h1>
      <h2> Header 2</h2>
    </>
  )
  function add(a, b) {
    return a + b;
  }

  const king = ["Goodwill", "Denzel", "JK", "Gilbert", "Joshua"]

  return (
    <div className="App">
      <button onClick={changeNumber}> click me</button>
      <h1>{number}</h1>
      {element}
      {add(3, 4)}
      {king.map((x) => (
        <TaskComponent name={x} />
      ))}






    </div>
  );
}

export default App;
