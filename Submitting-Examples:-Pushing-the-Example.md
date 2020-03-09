<!-- 2.3 -->
### Push New (Or Changes to an existing) Example to the RTI Community GitHub Repository

#### Add Your New Example to Your Local Repository

Once you have cloned your forked repository from GitHub you can start adding new
examples or editing existing examples. For instance, let's assume you want to
add a new example to the repository called Custom Transport to the
rticonnextdds-examples repository, which we are only going to implement in C.

First, you will need to create a new directory for the example.

```shell
cd /path/to/rticonnextdds-examples/examples
mkdir custom_transport
```

Now, create a `README.md` file that describing the example and the concept it
illustrates following the guidelines mentioned above.

Create a directory for each language in which the example is implemented—in
this case just C. Remember we use lowercase for directory names.

```shell
mkdir c
```

Now, change to the c directory and add the C files of your example includes.
Add also the `README.md` file describing how to build and run the C example
(see the guidelines mentioned in the
"[Coding Your Example][coding-your-example]" section in this document).

This is what your example directory structure should look like:

```plain
/path/to/rticonnextdds-examples/examples/custom_transport/
├── README.md
└── c/
    ├── README.md
    ├── custom_transport.c
    └── custom_transport.h
```

#### Commit Changes to your Local Repository

##### Commit Changes Using the GitHub Application

Open your GitHub application and click on the repository you are modifying—in
this case rticonnextdds-examples. Once in the repository view, if you click on
Changes, you will see all the repositories that have neither been committed to
your local repository nor synchronized with the remote forked repository.

Select the files you may have added or modified you want to commit to your local
repository. Add a comment describing your changes and click on Commit. Do not
click on Sync as well, as that will synchronize the changes with the remote
forked repository. We will do that later.

![Commit to GitHub repository][rticommunity-commit]

##### Commit Changes Using Git Command Line Tools

Change to the directory where you added the example within the local
repository. Run the the git "status" command to see the list of files you have
added or modified and are either untracked by the local repository or different
to the current version in the repository.

```shell
git status
```

Now, using the git "add" command, let the Git repository now the files you have
added or modified you want commit. Note that even modified files must be added
using this command—git add is basically used to specify the files that need
staged for the next commit. Git "add" works both with files and directories.
When adding directory, everything under the directory specified will be
recursively added. For instance:

```shell
git add custom_transport # Adds everything under the custom_transport directory

git add README.md c # Adds both the README.md file and everything under the c directory.
```

At this point, the changes you have added are staged for the next commit. You
can go ahead and run git commit. Use the -m parameter to describe the changes
you have made.

```shell
git commit -m "Added custom_transport example"
```

#### Sync (Push) Changes to your Fork Repository

Git is a distributed revision control system. It takes a peer-to-peer approach
to version control. When you commit your changes—as you would do in a
centralized revision control system like CVS—you do not commit your changes to
any central repository—you commit them locally to the repository you cloned in
your computer. This means you can keep track of all the changes you make, with
all the advantages of the use of revision control systems, without compromising
the integrity of the GitHub repository from which we ship our examples.

In Git you can configure remote repositories, so you can synchronize your
changes with different repositories. To push your changes to a remote repository
use the git “push” command:

```shell
git push <repository_name>
```

Likewise, to pull changes from a remote repository use the git “pull” command:

```shell
git pull <repository_name>
```

You can list the remote repositories in your repository using

```shell
git remote
```

By default, when you clone a Git repository from a bare repository—like you do
when you clone a repository that is in GitHub—the cloned repository
automatically includes the bare repository in the list of remote repositories
and it calls it origin. If you do not specify the repository you want to push or
pull your changes from in the command, Git will assume you want to synchronize
with the origin repository.

Note that when you clone a repository previously forked from
[rticommunity/rticonnextdds-examples][rticommunity-github-examples], you will be able to
synchronize only with the the forked repository (i.e., the repository in your
GitHub account). To synchronize your changes with our official (rticommunity)
repository you will have to use a different mechanism called Pull Request.

> You may add the [rticommunity/rticonnextdds-examples][rticommunity-github-examples]
> repository you forked from to the list of remote repositories. This would
> work to pull changes from the original repository. However to be able to push
> to the original repository, you will need to be in its contributors list.
> Pull Request easies the merging process, as you will see later in the
> document.

##### Push Changes Using the Github application

Once you have done a commit on the files you wanted to add to your local
repository. You will see a box with the list of Unsynced Commits. There you can
choose either to undo your commits or to synchronize your changes with the
remote forked repository.

Click on the "Sync" button and if there are no conflicts you should be able to
see the changes pushed in the forked repository in your user's web page on
Github.

![Sync GitHub repository][rticommunity-sync]

##### Push the Changes Using Git Command Line Tools

Once you have done a commit on the files you wanted to add to your local
repository you may push your changes to theS forked repository. Most probably,
you are the only user pushing to your fork of the repository, but it is always
good to check if there are changes in the remote repository before pushing. Use
the Git "pull" command for that.

```shell
git pull
```

Now that you have checked there are no conflicts with the code you are going to
push and the remote forked repository, you can push the changes you did in your
local commit using the Git "push" command.

```shell
git push
```

You should be now able to see the changes pushed in the forked repository in
your user's web page on GitHub, in our example
[fgaranda/rticonnextdds-examples](fgaranda-examples).

#### Pull Request

To synchronize your changes with the RTI Community Example Repository in GitHub
you will have to use a mechanism called Pull Request. That is, requesting the
repository collaborators to review the changes you made in your forked
repository and merge them onto the original repository.

> In order to accept your pull request, we need you to sign a Contributor
> License Agreement (CLA). Complete your CLA [here][rticommunity-cla]. You only
> need to do this once, we cross-check your Github username with the list of
> contributors who have signed the CLA.

To submit a Pull Request, go to your fork's webpage on Github and click on the
"Pull Request" button.

![Submit a Pull Request][rticommunity-pull-request]

### Posting the Example to the RTI Community Portal

Once we have reviewed your pull request, we will add your new example to the
[examples section][rticommunity-examples] in the RTI Community Portal. We will
base the example description on the `README.md` file you added.

[coding-your-example]: Submitting-examples:-creating-the-example.md#coding-your-example
[rticommunity-commit]: http://community.rti.com/sites/default/files/users/Fernando%20Garcia/github/commit.png
[rticommunity-github-examples]: https://github.com/rticommunity/rticonnextdds-examples
[rticommunity-sync]: http://community.rti.com/sites/default/files/users/Fernando%20Garcia/github/sync.png
[fgaranda-examples]: http://github.com/fgaranda/rticonnextdds-examples
[rticommunity-cla]: http://community.rti.com/cla
[rticommunity-pull-request]: http://community.rti.com/sites/default/files/users/Fernando%20Garcia/github/pull_request.png
[rticommunity-examples]: http://community.rti.com/examples