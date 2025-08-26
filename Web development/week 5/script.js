// variable
// daclaring variables
// 1. let keyword
// letvariable = Value;

let country = 'Kenya'; //statement
let Country = 'Russia'
let COUNTRY = 'USA'

// 2. const keywords
// const variablename = Value;

const pi = 3.14152;

console.log(COUNTRY)
console.log(pi)

// data type
// string - Text
// numbers - whole/decimal
// boolen - true/false
// null - empty Value
// underfined - declared variable, not asigned

// non primitive (complex)
// array -list of Item
// object - properties

let isStudent = true; //boolen
let StudentRecord = null; 
let studentMarks; //undefined

let Students = ['John' , 'Mark' , 'Jane' , 'Mercy'] //array

let car = {
    make: 'Toyota',
    model: 'Crown',
    YearofManufacture: '2025',
    Enginesize: '2000cc'

}
console.log(isStudent)
console.log(StudentRecord)
console.log(studentMarks)
console.log(Students[0])
console.log(car)

// operators =symbola that => action performance

// assignment operator = 
// arithmetic operators =mathematical operator

console.log(10+20)
console.log(10-20)
console.log(10*20)
console.log(10/20) 
console.log(10%8) //modulus

//comprison = compares values
// !=, !==, <, >, <=, >=, ===, ==

console.log(5 != "5") //false
console.log(5 !== "5") //false
console.log(5 !== 5) //true
console.log(5 == "5") //true
console.log(5 === "5") //false
console.log(5 === 5) //true
console.log(5 < 5) //false
console.log(5 > 5) //false
console.log(5 <= 5) //true
console.log(5 >= 5) //true

 //functions 

// function functionname(){
    
// }

function check(){
    console.log("how are you....")
}

check();

//function expression - store function as a value to a variable

// lar variablename - function(){
//    statements...
// }

let reply = function(){
    console.log("... I be common person")
}
reply();

// arrow function

// let variablename = () => (
//     statement
// )

let answer  = () => (
    'how do you do my friend'
)
answer();

//parameter (input) and return (output)


let divide = (numberOne, numberTwo) => {return numberOne/numberTwo;} 
    console.log()

    //area of triangle

function triangleArea(base, height) {
    return 0.5 * base * height;
}

console.log(triangleArea(20, 13));

//scope
//1. global - anywhere
//2. local - constrained to a block/functiob

const PI = 3.14152 //global variable

function circumference(radius){
    return 2 * PI * radius;
}

function test(){
    let message = 'I am local variable'
    console.log(message);
}

console.log(PI)

//DOM -document oblect model
//get elementbyid() - id tribute

let change = function(){
    //select the elements
    let intro = document.getElementById('intro')
    let body = document.getElementById('body')
    let paragraph = document.getElementById('paragraph')

    //manipulate - change
    body.style.backgroundColor = "lightgrey"
    body.style.margin = "50px"
    intro.textContent = "Introduction to Javascript Concepts"
    intro.style.textDecoration = "underline"
    paragraph.textContent = "Javascript is fun to use!"
    paragraph.style.color = "red"

    //add
    let newText = document.createElement("h3")
    newText.textContent = "This marks the end of our session on Introduction to JS!"
    newText.style.color = "green"
    newText.style.fontSize = "50px"
    document.body.appendChild(newText)

}