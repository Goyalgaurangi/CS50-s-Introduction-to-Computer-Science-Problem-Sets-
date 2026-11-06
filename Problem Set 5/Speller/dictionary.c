
// Implements a dictionary's functionality

#include "dictionary.h"
#include <ctype.h>
#include <stdbool.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <strings.h>

// Number of buckets in hash table
#define N 26

// Represents a node in the hash table
typedef struct node
{
    char word[LENGTH + 1];
    struct node *next;
} node;

// Hash table
node *table[N];

// Number of words in dictionary
unsigned int word_count = 0;

// Returns true if word is in dictionary, else false
bool check(const char *word)
{
    // Find hash value
    unsigned int index = hash(word);

    // Get linked list at that index
    node *cursor = table[index];

    // Search linked list
    while (cursor != NULL)
    {
        if (strcasecmp(cursor->word, word) == 0)
        {
            return true;
        }

        cursor = cursor->next;
    }

    return false;
}

// Hashes word to a number
unsigned int hash(const char *word)
{
    // Use first character (case-insensitive)
    return tolower(word[0]) - 'a';
}

// Loads dictionary into memory
bool load(const char *dictionary)
{
    // Open dictionary file
    FILE *source = fopen(dictionary, "r");

    // Check if file opened successfully
    if (source == NULL)
    {
        return false;
    }

    char word[LENGTH + 1];

    // Read words one by one
    while (fscanf(source, "%45s", word) != EOF)
    {
        // Allocate memory for new node
        node *new_node = malloc(sizeof(node));

        if (new_node == NULL)
        {
            fclose(source);
            return false;
        }

        // Copy word into node
        strcpy(new_node->word, word);

        // Calculate hash index
        unsigned int index = hash(word);

        // Insert node at beginning of linked list
        new_node->next = table[index];
        table[index] = new_node;

        // Increase word count
        word_count++;
    }

    // Close dictionary file
    fclose(source);

    return true;
}

// Returns number of words in dictionary
unsigned int size(void)
{
    return word_count;
}

// Unloads dictionary from memory
bool unload(void)
{
    // Visit every bucket
    for (int i = 0; i < N; i++)
    {
        node *cursor = table[i];

        // Free linked list
        while (cursor != NULL)
        {
            node *temp = cursor;
            cursor = cursor->next;
            free(temp);
        }

        table[i] = NULL;
    }

    return true;
}
