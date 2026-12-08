#include <stdlib.h>
#include "lists.h"

/**
 * insert_node - inserts a number into a sorted linked list
 * @head: pointer to the head pointer of the list
 * @number: number to insert
 * Return: address of the new node or NULL if allocation fails
 */
listint_t *insert_node(listint_t **head, int number)
{
    listint_t *new;
    listint_t *current;
    listint_t *prev;

    new = malloc(sizeof(listint_t));
    if (new == NULL)
        return (NULL);

    new->n = number;
    new->next = NULL;

    current = *head;
    prev = NULL;

    while (current != NULL && current->n < number)
    {
        prev = current;
        current = current->next;
    }

    if (prev == NULL)
    {
        new->next = *head;
        *head = new;
    }
    else
    {
        prev->next = new;
        new->next = current;
    }

    return (new);
}