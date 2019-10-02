## RTI Connext DDS Examples Repository
The purpose of this document is to explain the process for adding new examples to the RTI Community Examples Repository maintained in GitHub. 
## Location of the Examples Repository
The Examples Repository is located in [https://github.com/rticommunity](https://github.com/rticommunity). It is composed of a set of Git repositories that include examples of different features of RTI products.

The examples added to these repositories will “automatically” be posted to the examples section of the Community Portal, which can be found in http://community.rti.com/examples. The Community Portal server maintains a synchronized copy of each of these repositories, but the process of adding a new examples is not fully automated and must be done by hand on the community portal as described below.
## Process
### Create and Configure GitHub Account
The first thing you will need to do is create a new Github account. 

1. Go to [http://www.github.com](http://www.github.com)
2. Pick a username and password and create your new user.
3. Click on "sign up for free"

#### Install Git
To manage your GitHub repositories we recommend you to use the GitHub application in your computer. You can download this application from:
* [http://mac.github.com/](http://mac.github.com/) if you are using Mac (Mac OS X 10.7 and above).
* [http://windows.github.com/](http://windows.github.com/) if you are using Windows.
* [http://eclipse.github.com/](http://eclipse.github.com/) if you are developing with Eclipse.

If you are running on a different platform, you will have to use GitHub through the command line. To use GitHub through the command line, first install Git:

* Use the following instructions to install Git on Linux or Solaris
* Download Git for Mac from this website. Then install the DMG file.

Once you have installed Git, you can configure your settings. Open a terminal and:

1. Set the default name for Git to use when you commit (e.g., Fernando Garcia)

        git config --global user.name "Your Name Here"

2. Set your default email for Git to use when you commit. Use the email address you configure your GitHub account with. 

        git config --global user.email "your_email@example.com"

    > Your email address for Git should be the same one associated with your GitHub account. If it is not, see [this guide](https://help.github.com/articles/changing-your-primary-email-address) for help adding additional emails to your GitHub account. If you want to keep your email address hidden, [this guide](https://help.github.com/articles/keeping-your-email-address-private) may be useful to you. [[GitHub Installation Guide](https://help.github.com/articles/set-up-git)]

### Fork a GitHub Repository
If you want to start collaborating adding or modifying examples of one of our GitHub repositories, you will need to "fork" the GitHub repository you want to collaborate on. Forking is not a native Git concept. It is the special name given by GitHub to server-side clones. This clone provides the user a place to push changes without affecting the original repository until the changes are ready to be merged. 

To fork a repository, log in to GitHub and look for the repository you want to fork (e.g., [rticonnextdds-examples](https://github.com/rticommunity/rticonnextdds-examples)). Once you are in the repository webpage, look for the "Fork" button (see Figure) and click on it.

![Fork GitHub repository](http://community.rti.com/sites/default/files/users/Fernando%20Garcia/github/fork.png)

Wait a few seconds and you will see the forked repository in your account.

#### Clone Forked Repository in Your Computer
Once you have forked the repository (once it has been placed in your GitHub account) you will need to clone the repository in your computer to get a local copy you can work with.

##### Clone the Forked Repository Using the GitHub Application
Open the GitHub application and login with the user you created. You should see all the repositories you have in your account, including the one you just forked. If you are not able to see the forked repository, click on the refresh icon. 

Once you can see the repository, click on the "Clone to Computer Button" and select the directory where you want to download it.

![Clone GitHub repository](http://community.rti.com/sites/default/files/users/Fernando%20Garcia/github/clone_repository.png)

##### Clone the Forked Repository Using Command Line Tools
To clone the repository you just forked using the command line, go to your account on [http://github.com](http://github.com) and look for the repository you just forked. If, for instance, your account is fgaranda and the repository you forked is rticonnextdds-examples, the repository should be located in [http://github.com/fgaranda/rticonnextdds-examples](http://github.com/fgaranda/rticonnextdds-examples). 

Once you are in the forked repository website, click on HTTP and copy the repository URL (see Figure). This is the URL of the Git repository located in the GitHub servers that we are going to clone.

![Clone GitHub repository](http://community.rti.com/sites/default/files/users/Fernando%20Garcia/github/clone_repository_command_line.png)

Open a terminal and change to the directory where you want to clone the repository. For instance:

    cd /home/fgarcia/github

And then clone the repository using the URL you copied.

    git clone https://github.com/fgaranda/rticonnextdds-examples.git

### Create a New Example
Now that you have a clone (local copy) of the forked repository you want to contribute to, you can start editing examples. In this section we explain some conventions to follow when creating or modifying an example.

Under [http://github.com/rticommunity](http://github.com/rticommunity) you will find different examples repositories—they include `-example` in their name. Each of these repositories corresponds to an RTI product (e.g.,  rticonnextdds-examples corresponds to RTI Connext DDS Core). Make sure you choose the right repository before adding a new example.

In the following lines we describe the rticonnextdds-examples repository structure to give you an idea of the conventions we follow. As you can see, all the examples included in the repository are placed under the examples directory. Each example directory contains a README.md file with some documentation on the example, and a set of subdirectories with the implementation of the example in different languages. Each implementation of the example contains extra documentation on how to build and run the example in that language.

* _rticonnextdds-examples/_ — Top level directory.
    * _README.md_ — Description of the repository. This description is parsed and used in the GitHub website.
    * _examples/_ — Directory containing all the examples in the repository.
    * _content_filtered_topic/_ — Example on how to use Content Filtered Topics. We use snake case (in lowercase) for our directory names. Note also that we use lowercase for languages directory names (e.g., c, c++, java).
        * _README.md_ — Describes the concept the example illustrates and the overall architecture/approach used by the example. This description is common to all the languages.
        * _c/_ — C implementation of the example
            * _README.md_ — Explains how to build and run the C example. README.md files under each language's folder (e.g., c, c++, java, etc.). These files include specific instructions for each of language.
            * _USER_QOS_PROFILES.xml_ — QoS XML file pre generated using rtiddsgen. It should only be included in the example if it has been modified to include new QoS settings. You should illustrate, as we indicate below, how to modify these settings both via XML and programmatically.
            * _cft.idl_ — Sample IDL file. IDL files should be named after the example name. If the example name is too long you may use an acronym. The data type should be named after the example name as well.
            * _cft_publisher.c_ — Publisher application modified from the file generated using rtiddsgen. Do not include the Publisher application if the file generated does not need to be modified.
            * _cft_subscriber.c_ — Subscriber application modified from the file generated using rtiddsgen. Do not include the Subscriber application if the file generated does not need to be modified.
        * _c++/_
        * _java/_
    * _polling_read/_

#### Naming your example
Choose a self-explanatory name for your example. Our goal is to make it easier for users to find something matching their use case. Remember to use snake case (in lowercase) in directory names.

#### Coding your example
When coding your example take into account the following guidelines:

1. **IDL file, Data Type, and Topic names.**

    IDL files and Data Types should be named after the example name. If the example name you may use an acronym. For instance, in the Content Filtered Topic, we created a cft.idl IDL file with the following data type:

        struct cft {
            long x;
            long count;
        };

    In simple examples—just one topic per data type—leave the topic name generated by rtiddsgen by default (e.g., "cft Example"). This will make it easier for users to create sample publisher/subscriber applications using the IDL file. In more complex examples with different topics, use self-explanatory names to make the example easier to understand for users.

2. **QoS properties should be modified via XML (but we should also show how to modify them programmatically).**

    Many of the features that may be illustrated in our examples require tuning different QoS settings, which can be done either programmatically or via XML. 

    The convention in the examples repository is to modify these QoS settings via XML, making the code more readable. However, you should also include  in the publisher and subscriber applications—in comments—how to modify these QoS settings programmatically, so users can modify them uncommenting the code.

3. **Leave the generation of makefiles and Visual Studio projects to rtiddsgen.**

    Ideally, you should only check in an IDL file, and the Publisher or Subscriber code and QoS XML file generated by rtiddsgen. For instance, in the Content Filtered Topic C example we checked in the following files:
    * _README.md_
    * _USER_QOS_PROFILES.xml_
    * _cft.idl_
    * _cft_publisher.c_
    * _cft_subscriber.c_

    This way, users only need to run rtiddsgen -example <architecture_name> to generate a makefile or Visual Studio project they can use to compile the code, which makes it easier to support more platforms than with custom makefiles.

4. **Document the compilation of the example for every single language.**

    Example subfolders for every language include a README.md (see Content Filtered Topic C example directory structure above). These files include instructions on how to build and run examples on that language. You can follow the structure of the following existing documents:
    * [Waitsets Example README.md — C](https://github.com/rticommunity/rticonnextdds-examples/blob/master/examples/connext_dds/waitsets/c/README.md)
    * [Waitsets Example README.md — C++](https://github.com/rticommunity/rticonnextdds-examples/blob/master/examples/connext_dds/waitsets/c++/README.md)
    * [Waitsets Example README.md — C++03](https://github.com/rticommunity/rticonnextdds-examples/blob/master/examples/connext_dds/waitsets/c++03/README.md)
    * [Waitsets Example README.md — Java](https://github.com/rticommunity/rticonnextdds-examples/blob/master/examples/connext_dds/waitsets/java/README.md)
    * [Waitsets Example README.md — C#](https://github.com/rticommunity/rticonnextdds-examples/blob/master/examples/connext_dds/waitsets/cs/README.md)

    In some cases, the makefiles or Visual Studio projects generated by rtiddsgen will need to be modified to include more files or special flags. Make sure to document these changes in the README.md. 

5. **Other considerations**
    
    5.1. **Keep things as simple as possible.**
    
    It is important to keep the focus on the feature that you are trying to illustrate.
    
    5.2. **Focus on one single language first.**
    
    It is better to implement a great example in one language than implementing a good example in ten languages. You can always iterate and translate the example afterwards. Other people can contribute on this later as well.

#### Documenting your example
##### README.md
Every example must include a README.md in the example's top directory describing the example and the concept it illustrates. This document must provide enough information for users to know whether the example meets their needs without looking at the code. We will use the contents of this file later to include the example in the RTI Community Portal [examples section](http://community.rti.com/examples).

Your README.md should follow this structure (you can take Time Based Filter example README.md file as an example) 
* **Example Code -- Name of Example**
* **Concept**

    Explain the concept the example illustrates. For instance, if your example describes the use of Time Based Filters, describe what Time Based Filters are.

* **Example Description**

    Explain how the code applies the concepts explained above.

##### Comment your code

Comment your code when coding the example—do not be shy. Please, take into account that the example may be browsed by many kinds of users, including people that know nothing about our product. Use following tips to decide when and how to add a comment:

* Explain what you want to achieve with your code instead of just explaining what the does does. That is:

        /* send_period sleep of 0.25 seconds, i.e., the loop where we write
         * new samples will sleep for 0.25 seconds every iteration.*/
        struct DDS_Duration_t send_period = {0,250000000};

    as opposed to:

        /* Send period */
        struct DDS_Duration_t send_period = {0,250000000};

* Do not use C++-style comments in C.
* Comment out the code to change QoS settings programmatically.

### Push New (Or Changes to an existing) Example to the RTI Community GitHub Repository
#### Add Your New Example to Your Local Repository
Once you have cloned your forked repository from GitHub you can start adding new examples or editing existing examples. For instance, let's assume you want to add a new example to the repository called Custom Transport to the rticonnextdds-examples repository, which we are only going to implement in C.

First, you will need to create a new directory for the example.

    cd /path/to/rticonnextdds-examples/examples
    mkdir custom_transport 

Now, create a README.md file that describing the example and the concept it illustrates following the guidelines mentioned above.

Create a directory for each language in which the example is implemented—in this case just C. Remember we use lowercase for directory names.

    mkdir c

Now, change to the c directory and add the C files of your example includes. Add also the  README.md file describing how to build and run the C example (see the guidelines mentioned in the "[Coding Your Example](https://github.com/rticommunity/rticonnextdds-examples/wiki#coding-your-example)" section in this document).

This is what your example directory structure should look like:
* _/path/to/rticonnextdds-examples/examples/custom_transport/_
    * _README.md_ 
    * _c/_
        * _README.md_ 
        * _custom_transport.c_ 
        * _custom_transport.h_

#### Commit Changes to your Local Repository
##### Commit Changes Using the GitHub Application
Open your GitHub application and click on the repository you are modifying—in this case rticonnextdds-examples. Once in the repository view, if you click on Changes, you will see all the repositories that have neither been committed to your local repository nor synchronized with the remote forked repository.

Select the files you may have added or modified you want to commit to your local repository. Add a comment describing your changes and click on Commit. Do not click on Sync as well, as that will synchronize the changes with the remote forked repository. We will do that later.

![Commit to GitHub repository](http://community.rti.com/sites/default/files/users/Fernando%20Garcia/github/commit.png)

##### Commit Changes Using Git Command Line Tools
Change to the directory where you added the example within the local repository. Run the the git "status" command to see the list of files you have added or modified and are either untracked by the local repository or different to the current version in the repository.

    git status

Now, using the git "add" command, let the Git repository now the files you have added or modified you want commit. Note that even modified files must be added using this command—git add is basically used to specify the files that need staged for the next commit. Git "add" works both with files and directories. When adding directory, everything under the directory specified will be recursively added. For instance:

    git add custom_transport 
    # Adds everything under the custom_transport directory

    git add README.md c
    # Adds both the README.md file and everything under the c directory.

At this point, the changes you have added are staged for the next commit. You can go ahead and run git commit. Use the -m parameter to describe the changes you have made.

    git commit -m "Added custom_transport example"

#### Sync (Push) Changes to your Fork Repository
Git is a distributed revision control system. It takes a peer-to-peer approach to version control. When you commit your changes—as you would do in a centralized revision control system like CVS—you do not commit your changes to any central repository—you commit them locally to the repository you cloned in your computer. This means you can keep track of all the changes you make, with all the advantages of the use of revision control systems, without compromising the integrity of the GitHub repository from which we ship our examples.

In Git you can configure remote repositories, so you can synchronize your changes with different repositories. To push your changes to a remote repository use the git “push” command:

    git push <repository_name>

Likewise, to pull changes from a remote repository use the git “pull” command: 

    git pull <repository_name>

You can list the remote repositories in your repository using 

    git remote

By default, when you clone a Git repository from a bare repository—like you do when you clone a repository that is in GitHub—the cloned repository automatically includes the bare repository in the list of remote repositories and it calls it origin. If you do not specify the repository you want to push or pull your changes from in the command, Git will assume you want to synchronize with the origin repository.

Note that when you clone a repository previously forked from [http://github.com/rticommunity](http://github.com/rticommunity), you will be able to synchronize only with the the forked repository (i.e., the repository in your GitHub account). To synchronize your changes with our official (rticommunity) repository you will have to use a different mechanism called Pull Request.

>  You may add the [http://github.com/rticommunity](http://github.com/rticommunity) repository you forked from to the list of remote repositories. This would work to pull changes from the original repository. However to be able to push to the original repository, you will need to be in its contributors list. Pull Request easies the merging process, as you will see later in the document.


##### Push Changes Using the Github application
Once you have done a commit on the files you wanted to add to your local repository. You will see a box with the list of Unsynced Commits. There you can choose either to undo your commits or to synchronize your changes with the remote forked repository. 

Click on the "Sync" button and if there are no conflicts you should be able to see the changes pushed in the forked repository in your user's web page on Github.

![Sync GitHub repository](http://community.rti.com/sites/default/files/users/Fernando%20Garcia/github/sync.png)

##### Push the Changes Using Git Command Line Tools
Once you have done a commit on the files you wanted to add to your local repository you may push your changes to the forked repository. Most probably, you are the only user pushing to your fork of the repository, but it is always good to check if there are changes in the remote repository before pushing. Use the Git "pull" command for that.

    git pull

Now that you have checked there are no conflicts with the code you are going to push and the remote forked repository, you can push the changes you did in your local commit using the Git "push" command.

    git push

You should be now able to see the changes pushed in the forked repository in your user's web page on GitHub—in our example http://github.com/fgaranda/rticonnextdds-examples.

#### Pull Request

To synchronize your changes with the RTI Community Example Repository in GitHub you will have to use a mechanism called Pull Request. That is, requesting the repository collaborators to review the changes you made in your forked repository and merge them onto the original repository.

> In order to accept your pull request, we need you to sign a Contributor License Agreement (CLA). Complete your CLA here: http://community.rti.com/cla. You only need to do this once, we cross-check your Github username with the list of contributors who have signed the CLA.

To submit a Pull Request, go to your fork's webpage on Github and click on the "Pull Request" button.

![Submit a Pull Request](http://community.rti.com/sites/default/files/users/Fernando%20Garcia/github/pull_request.png)

### Posting the Example to the RTI Community Portal
Once we have reviewed your pull request, we will add your new example to the [examples section](http://community.rti.com/examples) in the RTI Community Portal. We will base the example description on the README.md fIle you added .