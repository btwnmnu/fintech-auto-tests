#!/bin/bash
# Script to run tests with environment selection and Allure reporting

set -e

# Colors for output
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo -e "${BLUE}=== Fintech Auto Tests Runner ===${NC}\n"

# Check if .env file exists
if [ ! -f .env ]; then
    echo -e "${YELLOW}Warning: .env file not found. Creating from .env.example...${NC}"
    if [ -f .env.example ]; then
        cp .env.example .env
        echo -e "${GREEN}.env file created. Please configure it before running tests.${NC}"
    else
        echo -e "${YELLOW}Creating default .env file...${NC}"
        cat > .env << EOF
ENVIRONMENT=local
BASE_URL=http://127.0.0.1:8000
EOF
    fi
fi

# Parse arguments
ENVIRONMENT=""
TEST_TYPE=""
OPEN_REPORT=false

while [[ $# -gt 0 ]]; do
    case $1 in
        --env|--environment)
            ENVIRONMENT="$2"
            shift 2
            ;;
        --type)
            TEST_TYPE="$2"
            shift 2
            ;;
        --open)
            OPEN_REPORT=true
            shift
            ;;
        --help|-h)
            echo "Usage: $0 [OPTIONS]"
            echo ""
            echo "Options:"
            echo "  --env, --environment ENV     Set environment (prod|local)"
            echo "  --type TYPE                  Run specific test type (api|ui|all)"
            echo "  --open                       Open Allure report after execution"
            echo "  --help, -h                   Show this help message"
            echo ""
            echo "Examples:"
            echo "  $0 --env prod --type api"
            echo "  $0 --env local --type ui --open"
            echo "  $0 --env prod --type all"
            exit 0
            ;;
        *)
            echo "Unknown option: $1"
            echo "Use --help for usage information"
            exit 1
            ;;
    esac
done

# Set environment if provided
if [ -n "$ENVIRONMENT" ]; then
    if [ "$ENVIRONMENT" = "prod" ] || [ "$ENVIRONMENT" = "local" ]; then
        export ENVIRONMENT="$ENVIRONMENT"
        echo -e "${GREEN}Environment set to: $ENVIRONMENT${NC}"
    else
        echo -e "${YELLOW}Invalid environment: $ENVIRONMENT. Must be 'prod' or 'local'${NC}"
        exit 1
    fi
fi

# Determine test type
if [ -z "$TEST_TYPE" ]; then
    TEST_TYPE="all"
fi

# Run tests
echo -e "\n${BLUE}Running $TEST_TYPE tests...${NC}\n"

case $TEST_TYPE in
    api)
        pytest tests/api/ -m api
        ;;
    ui)
        pytest tests/ui/ -m ui
        ;;
    all)
        pytest tests/
        ;;
    *)
        echo -e "${YELLOW}Invalid test type: $TEST_TYPE. Must be 'api', 'ui', or 'all'${NC}"
        exit 1
        ;;
esac

# Generate and open Allure report
if [ -d "allure-results" ] && [ "$(ls -A allure-results)" ]; then
    echo -e "\n${GREEN}Generating Allure report...${NC}"
    allure generate allure-results --clean -o allure-report
    
    if [ "$OPEN_REPORT" = true ]; then
        echo -e "${GREEN}Opening Allure report in browser...${NC}"
        allure open allure-report
    else
        echo -e "${GREEN}Allure report generated in: allure-report/${NC}"
        echo -e "${BLUE}To view the report, run: allure open allure-report${NC}"
    fi
else
    echo -e "${YELLOW}No Allure results found. Skipping report generation.${NC}"
fi

echo -e "\n${GREEN}Done!${NC}"

