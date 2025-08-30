let my_str = "hello world python";

let words = my_str.split(" ");
let reversed_words = [];

for (let word of words) {
    let reversed_word = "";
    for (let ch of word) {
        reversed_word = ch + reversed_word; // prepend character
    }
    reversed_words.push(reversed_word);
}

let res = reversed_words.join(" ");
console.log(res);
