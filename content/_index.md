---
title: Introduction
type: docs
---

# Pygame Zero: Dino Run Tutorial

Pygame Zero is a wrapper around Pygame, a popular Python game engine. The advantage of Pygame Zero is that it presents a very simple and streamlined interface, meaning it takes very little work to make complete games.

The features in Pygame Zero are very similar to those found in Scratch, and are designed for programmers with no experience in text-based coding.

<img src="/python-dino-jump/part-4/classic_day.webp" alt="Dino Run in classic mode" style="width:400px;"/>

<img src="/python-dino-jump/part-4/colour_night.webp" alt="Dino Run in colour mode, at night" style="width:400px;"/>

In this tutorial we'll make our own version of the dinosaur game that Chrome shows when there's no internet. Jump over the cacti, duck under the flying pterodactyls, and see how far you can run. The game gets faster as you go, and day turns into night!

You can play it in **classic** mode, in grey and white just like the original, or switch to **colour** mode at any time.

The game is split into four parts:

- **Part 1** - draw the desert, put the dino on it, and make it jump and run
- **Part 2** - cacti to jump over, crashing, a score that speeds the game up, and play again
- **Part 3** - ducking, flying birds, clouds and pebbles, and sounds
- **Part 4** - day and night, the moon and stars, and colour mode

Most steps end with something to try, so you can press **Play** and watch your game grow.

## Getting set up

See https://codewith.mu/en/download for download links and instructions for installing Mu on your platform.

The Mu installer also installs Pygame and Pygame Zero.

If you have any trouble installing Mu, as a fallback you can download PortaMu from that same page. You don't need a pen drive as the website suggests. PortaMu will simply run anywhere without being installed. Just download and unzip it onto your desktop.

It is not a good idea to run the portable and the fully installed version of Mu on the same system, as they can sometimes interfere with each other and break both installations.

## Launching Mu

The first time you start Mu you might be asked which mode you want to work in. For this project you will be using Pygame Zero. If you already have Mu open in a different mode you can switch using the mode button in the top left.

If you use a different editor instead of Mu, put `import pgzrun` at the very top of your program, and `pgzrun.go()` as the very last line.

## Assets

This game uses pictures for the dino, the cacti, the birds, the clouds and the moon, and a few sounds. You can download them all in one go here: [dino-run-assets.zip](/python-dino-jump/dino-run-assets.zip). The first page of Part 1 tells you where to put them.

## How to read the code boxes

Type in everything you see in the code boxes. Python cares about the spaces at the start of each line, so keep the indenting exactly the same. Lines starting with `#` are notes for humans, and the computer ignores them.

When a step says **Change** or **Replace**, edit the code you already have rather than adding a second copy. The **Starting Point** pages are just for checking your code, so you don't need to type them in.
