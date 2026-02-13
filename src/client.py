'''
CS 3700 - Networking & Distributed Computing - Fall 2025
Instructor: Thyago Mota
Student(s):
Description: Project 02 - Incidents WS (models)
'''

import requests

API_URL = 'http://127.0.0.1:5000/incidents'

# TODO #4: implement the API client according to the instructions
if __name__ == '__main__':
    #get key, year, country from user
    api_key = input('Enter your API key: ')
    year = input('Enter the year of incidents to search for (e.g., 2020): ')
    country = input('Enter the country of incidents to search for (e.g., United States): ')

    queries = {
        'key': api_key,
        'year': year,
        'country': country
    }

    #make GET request to the API
    response = requests.get(API_URL, params=queries)
    #check response status
    if response.status_code == 200:
        incidents = response.json()
        print(f'Found {len(incidents)} incidents for year {year} in {country}:')
        for incident in incidents:
            print(f"- {incident['event_date']}: {incident['description']}")
    elif response.status_code == 404:
        print('No incidents found for the given criteria.')
    elif response.status_code == 401 or response.status_code == 403:
        print('Unauthorized: Invalid API key.')
    #connection or other error
    elif response.status_code >= 500:
        print(f'Error: Received status code {response.status_code} from the API.')  
    else:
        print('An unexpected error occurred.')
