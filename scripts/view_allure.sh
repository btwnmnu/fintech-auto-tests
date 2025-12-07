#!/bin/bash
# Quick script to view Allure report

if [ ! -d "allure-results" ] || [ -z "$(ls -A allure-results 2>/dev/null)" ]; then
    echo "No Allure results found. Run tests first to generate results."
    exit 1
fi

echo "Generating Allure report..."
allure generate allure-results --clean -o allure-report

echo "Opening Allure report in browser..."
allure open allure-report

