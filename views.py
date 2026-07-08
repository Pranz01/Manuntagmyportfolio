from django.shortcuts import render
from .models import Project


def portfolio_index(request):
    projects = Project.objects.all()

    context = {
        'projects': projects,

        # Personal Information
        'name': 'Pranzen S. Manuntag',
        'tagline': '2nd Year Computer Engineering Student | Aspiring Software Engineer & Web Developer',

        # About Me
        'about': (
            'Hello! I am Pranzen S. Manuntag, a second-year Bachelor of Science in '
            'Computer Engineering student at Holy Angel University. I am passionate '
            'about software development, web development, and emerging technologies. '
            'I enjoy creating websites, learning new programming languages, and '
            'building projects that strengthen my technical skills. Currently, I am '
            'expanding my knowledge in HTML, CSS, Python, Django, and C++ as I work '
            'toward becoming a professional software engineer. Outside academics, I '
            'enjoy going to the gym, playing online games, listening to music, and '
            'continuously learning new technologies.'
        ),

        # Career Objective
        'objective': (
            'My goal is to become a skilled software engineer capable of developing '
            'innovative and user-friendly applications that solve real-world problems. '
            'I strive to continuously improve my programming skills, gain industry '
            'experience, and contribute to meaningful technology projects.'
        ),

        # Education
        'education': (
            'Bachelor of Science in Computer Engineering\n'
            'Holy Angel University\n'
            'Second Year Student\n'
            'Angeles City, Pampanga'
        ),

        # Contact
        'email': 'your-email@example.com',
        'location': 'Pampanga, Philippines',
        'github': 'https://github.com/yourusername',

        # Skills
        'skills': [
            'HTML',
            'CSS',
            'Python',
            'Django',
            'C++',
            'Git & GitHub',
            'Visual Studio Code',
            'Problem Solving',
            'Critical Thinking',
            'Communication',
            'Teamwork',
            'Time Management',
            'Computer Hardware',
            'Microsoft Office',
            'Continuous Learning',
        ],

        # Hobbies
        'hobbies': [
            '🏋️ Going to the Gym',
            '💻 Web Development',
            '🌐 Learning Django',
            '🎮 Playing Online Games',
            '🎵 Listening to Music',
            '📚 Learning New Technologies',
        ],

        # Languages
        'languages': [
            'English',
            'Filipino',
            'Kapampangan',
        ],
    }

    return render(request, 'portfolio/index.html', context)