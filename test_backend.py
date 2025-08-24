#!/usr/bin/env python3
"""
Simple test script to verify the Flask backend functionality
Run this after starting the Docker containers
"""

import requests
import json
import time

BASE_URL = "http://localhost:8000/api"

def test_backend():
    print("Testing Survey Application Backend...")
    print("=" * 50)
    
    # Test 1: Check if server is running
    try:
        response = requests.get(f"{BASE_URL}/surveys")
        print(f"✓ Server is running (Status: {response.status_code})")
    except requests.exceptions.ConnectionError:
        print("✗ Cannot connect to server. Make sure Docker containers are running.")
        print("Run: docker-compose up -d")
        return False

    # Test 2: Create a survey
    print("\n2. Creating a test survey...")
    survey_data = {
        "user_name": "test_user",
        "survey_name": "Test Survey",
        "version": "3.0",
        "description": "A test survey for validation",
        "questions": [
            {
                "question_text": "What is your favorite color?",
                "question_type": "multiple_choice",
                "order_index": 1,
                "is_required": True,
                "options": ["Red", "Blue", "Green", "Yellow"]
            },
            {
                "question_text": "Please provide additional comments:",
                "question_type": "text",
                "order_index": 2,
                "is_required": False
            }
        ]
    }
    
    try:
        response = requests.post(
            f"{BASE_URL}/surveys",
            json=survey_data,
            headers={"Content-Type": "application/json"}
        )
        
        if response.status_code == 201:
            survey = response.json()
            survey_id = survey["id"]
            print(f"✓ Survey created successfully (ID: {survey_id})")
        else:
            print(f"✗ Failed to create survey: {response.status_code}")
            print(f"Response: {response.text}")
            return False
    except Exception as e:
        print(f"✗ Error creating survey: {e}")
        return False
    
    # Test 3: Get the created survey
    print("\n3. Retrieving the created survey...")
    try:
        response = requests.get(f"{BASE_URL}/surveys/{survey_id}")
        if response.status_code == 200:
            survey = response.json()
            print(f"✓ Survey retrieved successfully")
            print(f"  - Name: {survey['survey_name']}")
            print(f"  - User: {survey['user_name']}")
            print(f"  - Questions: {len(survey['questions'])}")
        else:
            print(f"✗ Failed to retrieve survey: {response.status_code}")
            return False
    except Exception as e:
        print(f"✗ Error retrieving survey: {e}")
        return False
    
    # Test 4: Submit a response
    print("\n4. Submitting a survey response...")
    response_data = {
        "survey_id": survey_id,
        "respondent_name": "John Doe",
        "answers": [
            {
                "question_id": survey["questions"][0]["id"],
                "answer_text": "Blue"
            },
            {
                "question_id": survey["questions"][1]["id"],
                "answer_text": "This is a great survey!"
            }
        ]
    }
    
    try:
        response = requests.post(
            f"{BASE_URL}/responses",
            json=response_data,
            headers={"Content-Type": "application/json"}
        )
        
        if response.status_code == 201:
            response_obj = response.json()
            print(f"✓ Response submitted successfully (ID: {response_obj['id']})")
        else:
            print(f"✗ Failed to submit response: {response.status_code}")
            print(f"Response: {response.text}")
            return False
    except Exception as e:
        print(f"✗ Error submitting response: {e}")
        return False
    
    # Test 5: Get survey summary
    print("\n5. Getting survey summary...")
    try:
        response = requests.get(f"{BASE_URL}/responses/survey/{survey_id}/summary")
        if response.status_code == 200:
            summary = response.json()
            print(f"✓ Survey summary retrieved successfully")
            print(f"  - Total responses: {summary['total_responses']}")
        else:
            print(f"✗ Failed to get survey summary: {response.status_code}")
            return False
    except Exception as e:
        print(f"✗ Error getting survey summary: {e}")
        return False
    
    # Test 6: List all surveys
    print("\n6. Listing all surveys...")
    try:
        response = requests.get(f"{BASE_URL}/surveys")
        if response.status_code == 200:
            surveys = response.json()
            print(f"✓ Retrieved {len(surveys)} surveys")
        else:
            print(f"✗ Failed to list surveys: {response.status_code}")
            return False
    except Exception as e:
        print(f"✗ Error listing surveys: {e}")
        return False
    
    print("\n" + "=" * 50)
    print("🎉 All tests passed! Backend is working correctly.")
    return True

if __name__ == "__main__":
    print("Make sure to start the Docker containers first:")
    print("docker-compose up -d")
    print("Then wait a few seconds for services to start...")
    print()
    
    # Wait a bit for services to be ready
    time.sleep(3)
    
    success = test_backend()
    if not success:
        print("\n❌ Some tests failed. Check the Docker containers and try again.")
        exit(1)
