import random
word_bank = ['apple', 'makeup', 'cloth', 'bag', 'purple',
              'dance', 'rizz', 'baddie']
word = random.choice(word_bank)
guessedword= ['_'] * len(word)
revealed_letters = random.sample(range(len(word)), min(2, len(word)))
for index in revealed_letters:
   guessedword[index] = word[index]
attempts = 7

while attempts > 0:
  print('\nCurrent word: ' + ' '.join(guessedword))

  guess = input('Guess a letter: ').lower()

  if guess in word:
    for i in range(len(word)):
        if word[i] == guess:
            guessedword[i] = guess
        print('Great guess!')
  else:
    attempts -= 1
    print('Wrong guess! Attempts left: ' + str(attempts))
  if '_' not in guessedword:
    print('\nCongratulations!! You guessed the word: ' + word)
    break

if attempts == 0 and '_' in guessedword:
  print('\nYou\'ve run out of attempts! The word was: ' + word)