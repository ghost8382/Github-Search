import requests
from django.shortcuts import render, redirect


def search(request):
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        if username:
            return redirect('profile', username=username)
    return render(request, 'profiles/search.html')


def profile(request, username):
    user_response = requests.get(f'https://api.github.com/users/{username}', timeout=10)

    if user_response.status_code == 404:
        return render(request, 'profiles/profile.html', {
            'error': f'User "{username}" was not found on GitHub.'
        })

    if user_response.status_code != 200:
        return render(request, 'profiles/profile.html', {
            'error': 'GitHub API error. Please try again later.'
        })

    user_data = user_response.json()

    repos_response = requests.get(
        f'https://api.github.com/users/{username}/repos?per_page=100',
        timeout=10
    )

    repos = []
    if repos_response.status_code == 200:
        repos = sorted(
            repos_response.json(),
            key=lambda r: r['stargazers_count'],
            reverse=True
        )

    context = {
        'username': user_data.get('login'),
        'name': user_data.get('name'),
        'avatar_url': user_data.get('avatar_url'),
        'public_repos': user_data.get('public_repos'),
        'followers': user_data.get('followers'),
        'repos': repos,
    }

    return render(request, 'profiles/profile.html', context)
