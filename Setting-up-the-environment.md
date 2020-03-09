<!-- 2.1 -->
### Create and Configure GitHub Account

The first thing you will need to do is create a new Github account.

1. Go to [GitHub main page][github].
2. Pick a username and password and create your new user.
3. Click on "sign up for free".


#### Install Git

To manage your GitHub repositories we recommend you to use the GitHub
application in your computer. You can download this application from [GitHub
desktop page][github-desktop]:

If you are developing with Eclipse, you can use the [GitHub
addon][eclipse-github] If you are
running on a different platform, you will have to use GitHub through the command
line. To use GitHub through the command line, first install Git:

- Use the following instructions to install Git on Linux or Solaris
- Download Git for Mac from this website. Then install the DMG file.

Once you have installed Git, you can configure your settings. Open a terminal
and:

1.  Set the default name for Git to use when you commit (e.g., Fernando Garcia)

    ```shell
    git config --global user.name "Your Name Here"
    ```

2.  Set your default email for Git to use when you commit. Use the email address
    you configure your GitHub account with.

    ```shell
    git config --global user.email "your_email@example.com"
    ```

    > Your email address for Git should be the same one associated with your
    > GitHub account. If it is not, see [this guide][github-primary-email] for
    > help adding additional emails to your GitHub account. If you want to keep
    > your email address hidden, [this guide][github-private-email] may be
    > useful to you. [[GitHub Installation Guide][github-setup-git]]

### Fork a GitHub Repository

If you want to start collaborating adding or modifying examples of one of our
GitHub repositories, you will need to "fork" the GitHub repository you want to
collaborate on. Forking is not a native Git concept. It is the special name
given by GitHub to server-side clones. This clone provides the user a place to
push changes without affecting the original repository until the changes are
ready to be merged.

To fork a repository, log in to GitHub and look for the repository you want to
fork (e.g., [rticonnextdds-examples][rticommunity-github-examples]). Once you
are in the repository webpage, look for the "Fork" button (see Figure) and
click on it.

![Fork GitHub
repository]()

Wait a few seconds and you will see the forked repository in your account.

#### Clone Forked Repository in Your Computer

Once you have forked the repository (once it has been placed in your GitHub
account) you will need to clone the repository in your computer to get a local
copy you can work with.

##### Clone the Forked Repository Using the GitHub Application

Open the GitHub application and login with the user you created. You should see
all the repositories you have in your account, including the one you just
forked. If you are not able to see the forked repository, click on the refresh
icon.

Once you can see the repository, click on the "Clone to Computer Button" and
select the directory where you want to download it.

![Clone GitHub repository][rticommunity-github-fork]

##### Clone the Forked Repository Using Command Line Tools

To clone the repository you just forked using the command line, go to your
account on [GitHub][github] and look for the repository you just forked. If,
for instance, your account is fgaranda and the repository you forked is
rticonnextdds-examples, the repository should be located in
[fgaranda/rticonnextdds-examples][fgaranda-fork].

Once you are in the forked repository website, click on HTTP and copy the
repository URL (see Figure). This is the URL of the Git repository located in
the GitHub servers that we are going to clone.

![Clone GitHub repository][rticomminity-github-clone]

Open a terminal and change to the directory where you want to clone the
repository. For instance:

```shell
cd /home/fgarcia/github
```

And then clone the repository using the URL you copied.

```shell
git clone https://github.com/fgaranda/rticonnextdds-examples.git
```

[github]: http://www.github.com
[github-desktop]: https://desktop.github.com/
[eclipse-github]: https://marketplace.eclipse.org/content/github-extensions
[github-primary-email]: https://help.github.com/articles/changing-your-primary-email-address
[github-private-email]: https://help.github.com/articles/keeping-your-email-address-private
[github-setup-git]: https://help.github.com/articles/set-up-git
[rticommunity-github-examples]: https://github.com/rticommunity/rticonnextdds-examples
[rticommunity-github-fork]: http://community.rti.com/sites/default/files/users/Fernando%20Garcia/github/fork.png
[fgaranda-fork]: http://github.com/fgaranda/rticonnextdds-examples
[rticomminity-github-clone]: http://community.rti.com/sites/default/files/users/Fernando%20Garcia/github/clone_repository_command_line.png