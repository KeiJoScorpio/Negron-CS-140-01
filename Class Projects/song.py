# Keishlannie Negron, CS-140, Spring 2026, Section 01
# Programing Project Chapter 1: Song
#
# This program's behavior is to output the cumulative song,
# "There Was An Old Woman Who Swallowed A Fly", using main and helper functions
# to reduce redundancy of printing the verses.

def main():
    verse1()
    print()
    verse2()
    print()
    verse3()
    print()
    verse4()
    print()
    verse5()
    print()
    verse6() # Custom verse
    print()
    verse7()
    print()

# Verse Functions

def verse1():
    print("There was an old woman who swallowed a fly.")
    endingFly()

def verse2():
    printIntro("spider")
    printReasonSpider()
    chainSpider()

def verse3():
    printIntro("bird")
    printReasonBird()
    chainBird()

def verse4():
    printIntro("cat")
    printReasonCat()
    chainCat()

def verse5():
    printIntro("dog")
    printReasonDog()
    chainDog()

def verse6():
    printIntro("pig")
    printReasonPig()
    chainPig()

def verse7():
    printIntro("horse")
    printReasonHorse()

# Shared Intro Line

def printIntro(animal):
    print("There was an old woman who swallowed a " + animal + ",")

# Reason Lines

def printReasonFly():
    print("I don't know why she swallowed that fly,")

def printReasonSpider():
    print("That wriggled and iggled and jiggled inside her.")

def printReasonBird():
    print("How absurd to swallow a bird.")

def printReasonCat():
    print("Imagine that to swallow a cat.")

def printReasonDog():
    print("What a hog to swallow a dog.")

def printReasonPig():
    print("A trick that big to swallow a pig.")

def printReasonHorse():
    print("She died of course.")

# Culmulative Lines

def chainPig():
    print("She swallowed the pig to catch the dog,")
    chainDog()

def chainDog():
    print("She swallowed the dog to catch the cat,")
    chainCat()

def chainCat():
    print("She swallowed the cat to catch the bird,")
    chainBird()

def chainBird():
    print("She swallowed the bird to catch the spider,")
    chainSpider()

# Lower-level lines

def chainSpider():
    print("She swallowed the spider to catch the fly,")
    endingFly()

def endingFly():
    printReasonFly()
    print("Perhaps she'll die.")

# Call Main function

main()
