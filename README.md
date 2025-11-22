# final-project-the-critical-reviewers
Collaborators: Sam Weiss, Akshay Mehta, Korgan Atillasoy

final-project-the-critical-reviewers created by GitHub Classroom
Tech Report:
We have 1414 data entries, which we believe will be plenty of data to perform the analysis that we would like to perform. Since we only were able to scrape 2023 data, 
we will not be able to perform a longitudinal analysis of the decay of The Critical Review, but we will be able to get great information about different majors,
professors, and classes.

Our identifying attributes include information about the start and end date of the reports, the classes they rated, the ratings they gave, the section they were in, 
and the answers they gave to specific Critical Review survey questions. We scraped our data directly from the The Critical Review website, using the data they already 
track about ratings. Our sample seems to be a little bit large compared to the expected number of entries, and as far as privacy, we did not gather any data about the 
private information of raters. It is all anonymous, just like the website itself.

Regarding the cleanliness of our data, there really was not much need of cleaning duplicates as each entry corresponds to a rating that one user has completed, so the
data is already unique. There are some missing values for course 6 rating/course 7 rating/etc because a user can choose how many courses they wish to rate.
This is not very impactful to our ability to process the data because these values are not technically "missing." They just don't exist and would not impact our data regardless.
There isn't much analysis of mins and maxes that we can do about our data as the ratings only go from 1 to 5, and the rest of the data is categorical. We can perform 
deeper analysis such as average ratings later on during the analysis portion of the assignment, but for now, we only have the data. We did not seem to encounter issues with
the datatypes of fields, except we did have issues with the time ratings, as we originally decided to represent them as integers, but we realized that some people wrote out
"10 hours" or "12 hours" rather just "10" or "12", so it seemed that the only reliable way to collect this data was as a string, and then we will later extract the specific
numbers from the strings by filtering out letters. As of now, it does not appear that we will need to throw any of our data away, except for one user, who simply wrote "a lot" for several time commitment fields. This could change, for instance, if there are some pieces of data that do not contain the intended information, such as if a user enters their answers into the wrong questions. We decided that trying to juggle this data and trying to figure out where it should actually be located would not scale well to 1416 entries, and is, in the end, more trouble than it is worth.

Summary:
In scraping our data, we had a few issues with mismatching user answers or non-uniform answers that may make it difficult to do a full analysis. Our strategy moving forward
will be to try to extract uniform data when it is scalable, and to omit data where it is not. All in all, most of the data we gathered is categorical, such as a custom answer
that a user has typed in. This kind of data is not all that useful to us on a macro level, so we anticipate focusing on the numerical data, such as ratings, and its relationship
to the categorical data, specifically the categorical data that can fit into one of multiple distinct categories, such as professor names, department names, yes or no questions,
or class names.
