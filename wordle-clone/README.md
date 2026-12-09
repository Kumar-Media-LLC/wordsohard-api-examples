# Wordle-style game (one HTML file)

A complete five-letter guessing game in a single file: a 6x5 grid, an on-screen keyboard, two-pass color scoring that handles repeated letters, and guess validation through the WordSoHard check endpoint.

```
GET https://wordsohard.com/api/v1/check/{word}
```

## Run it

Download `index.html` and open it in a browser. No build step, no server, no API key.

## Learn how it works

The full step-by-step tutorial, written for students and CS classes, is on WordSoHard:
[Build a Wordle Clone](https://wordsohard.com/guides/build-a-wordle-clone)

If the API cannot be reached, the game accepts the guess instead of blocking the player, so it still works offline.
