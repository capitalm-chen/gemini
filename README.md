# Before using this script

1. Open a project
2. Open Vertex API by visiting https://console.cloud.google.com/apis/api/aiplatform.googleapis.com/metrics in your project.
3. Open a service account in your project.
4. Grant roles: Vertex AI User and Vertex AI express User to the service account.
5. Generate a JSON key.
6. `export GOOGLE_APPLICATION_CREDENTIALS={path to key.json}`
7. `export GEMINI_API_KEY={Gemini API key}`
8. `export GOOGLE_CLOUD_PROJECT={project ID}`
9. `export GOOGLE_GENAI_USE_VERTEXAI=True`
10. `export GOOGLE_CLOUD_LOCATION=global`

# Example

https://storage.googleapis.com/demo-data-for-capitalm/gemini-conversation.html

- Please be patient while waiting for the response.