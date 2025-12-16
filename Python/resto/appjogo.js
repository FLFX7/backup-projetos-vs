

[
{
    name: "hotdog",
    img: "hotdog.png"
},

{
    name: "ice-cream",
    img: "ice-cream.png"

},

{name: "milkshake",
    img:"milkshake.png"

},

{name: "pizza",
    img: "pizza.png"


},
];

cardArray.sort(() => 0.5 - Math.random ());
const gridDisplay = document.querySelector ("#grid");
const resultDisplay = document.querySelector ("#result");
const imgFolder = "images/";
const imgCover = "blank.png";
const imgWhite = "white.png";

function createBoard (){
for (let i=0; i<cardArray.length; i++) {
   const card = document.createElement ("img");
   card.src = imgFolder + imgCover;
   grindDisplay.appendChild (card); 
}

}




console.log(cardArray);