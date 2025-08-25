#!/bin/bash

echo "Waiting for Neo4j to be ready..."
# More robust check for Neo4j readiness
for i in {1..30}; do
    nc -z neo4j 7687 && echo "Neo4j is up!" && break
    echo "Waiting for Neo4j... ($i/30)"
    sleep 3
done

echo "Setting up Neo4j connection..."
# First try to install labels
python manage.py install_labels

echo "Running migrations..."
python manage.py migrate

echo "Starting Django server..."
python manage.py runserver 0.0.0.0:8000