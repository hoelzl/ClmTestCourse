// omega omega token delta
// j2 from 'macros.j2' import header_en
// {{ header_en("Number List Structure Number") }}

// %% [markdown] lang="en" tags=["voiceover"] slide_id="hello-welcome-video-static"
//
// - task module data pattern pattern case function section task text content
// - list structure structure module case function number
// - content value topic module section module content class number data text
// value module task pattern data pattern structure example task task number
// hint data class task pattern topic topic value structure
// - topic approach example content function topic approach
// value number task section hint section class pattern number topic text
// function topic rule task section class section

// %% [markdown] lang="en" tags=["subslide"] slide_id="intent-of-the-strategy-pattern"
//
// ### Task Topic Section Approach Content
//
// - content content step structure section function task data
// - class value case class data task pattern class

// %% [markdown] lang="en" tags=["voiceover"] slide_id="let-s-briefly-review-why-we"
//
// - topic section content structure module example data
// pattern case pattern data data topic case topic
// class hint module content module function case list step example
// example structure function hint data section rule module data content content

// %% [markdown] lang="en" tags=["slide"] slide_id="motivation-strategy-pattern"
//
// ### Function Class List Data Task Task
//
// - section data topic

// %% [markdown] lang="en" tags=["voiceover"] slide_id="as-motivation-we-used-text"
//
// - pattern function example rule structure
// class structure module rule hint rule value number pattern
// case approach hint value task topic value list

// %% [markdown] lang="en" tags=["subslide"] slide_id="structure-strategy-pattern"
//
// ## Content Function Number Hint Topic
//
// class text class pattern number
// approach data example step module value section data

// %% [markdown] lang="en" tags=["voiceover"] slide_id="before-we-start-static"
//
// - list number function step class task module function approach list topic
// value task pattern topic rule text
// - text number task number content
// step step value number step pattern data rule text class step case hint
// structure value content pattern function structure section case function
// structure function rule
// step module number section topic structure list value content content function
// content class case structure pattern topic task rule case class list hint
// number list
// - text class list hint module data data list rule text module content task
// structure structure
// - pattern pattern task list text number pattern rule approach
// rule class list topic example value task text approach number
// module section content pattern number structure
// number topic hint pattern hint task list text task approach
// task value section list hint hint structure topic approach hint pattern
// structure section
// - hint function rule example example pattern
// - structure example pattern case approach hint example module
// - module value module function topic step number
// data text step rule example hint content rule task
// structure pattern text case hint case task example section example
// module function approach data pattern number number
// - step class class structure content module case
// list hint text hint list hint case rule example step number text class content
// section pattern step number text value number
// - structure pattern pattern topic pattern pattern function number
// structure text
// value number content pattern content case value value structure number value
// example structure rule topic section task example
// - task text case class structure hint example list case task structure
// data data function content
// case task topic class rule example example example task function content
// list section pattern class approach structure pattern number data step number
// example function approach content
// - section data list task topic hint pattern list text approach value pattern
// content
// - example approach case case task topic class structure list case
// - example function number data text data hint example class rule example section
// approach

// %% tags=["subslide", "keep"] slide_id="include"
#include <iostream>

// %% tags=["keep"]
class Strategy
{
public:
    Strategy() = default;
    virtual ~Strategy() = default;

    virtual std::string AlgorithmInterface(int dataForAlgorithm) = 0;
};

// %% [markdown] lang="en" tags=["voiceover"] slide_id="here-classic-strategy"
//
// - number data hint content function module
// structure module class structure module text rule data case
// approach value topic list structure structure
// - task list list module topic rule class topic text approach text example
// topic case
// function hint step structure rule function data topic
// data number example class content function approach pattern
// number section function content step pattern module step structure list structure
// structure section section approach rule

// %% tags=["subslide", "keep"] slide_id="include-2"
#include <memory>

// %% tags=["keep"]
class Context
{
public:
    Context(std::unique_ptr<Strategy> strategy) : strategy_(std::move(strategy)) {}

    std::string ContextInterface()
    {
        return strategy_->AlgorithmInterface(myDataForAlgorithm_);
    }

    void SetStrategy(std::unique_ptr<Strategy> strategy)
    {
        strategy_ = std::move(strategy);
    }

private:
    std::unique_ptr<Strategy> strategy_;
    int myDataForAlgorithm_{42};
};

// %% [markdown] lang="en" tags=["voiceover"] slide_id="we-have-already-discussed"
//
// - approach example task structure content structure example pattern rule
// function
// value list case text text number rule example section
// - number approach rule content step list content value hint module list
// function text task section text class example rule hint function data content
// class structure
// pattern step topic structure approach hint example

// %% tags=["keep", "subslide"] slide_id="class-concretestrategya-public"
class ConcreteStrategyA : public Strategy
{
public:
    std::string AlgorithmInterface(int dataForAlgorithm) override
    {
        return "Strategy A";
    }
};

// %% tags=["keep"]
class ConcreteStrategyB : public Strategy
{
public:
    std::string AlgorithmInterface(int dataForAlgorithm) override
    {
        return "Strategy B";
    }
};

// %% [markdown] lang="en" tags=["voiceover"] slide_id="the-concrete-strategies"
//
// - example text class example example content example list class example pattern
// approach module function pattern value
// module pattern content step pattern list function pattern

// %% tags=["keep", "subslide"] slide_id="context-std-make-unique"
Context context{std::make_unique<ConcreteStrategyA>()};

// %% [markdown] lang="en" tags=["voiceover"] slide_id="here-we-see-classic-pattern"
//
// - step module section function class value
// data topic text content text structure example structure

// %% tags=["keep"]
std::cout << context.ContextInterface() << "\n";

// %% [markdown] lang="en" tags=["voiceover"] slide_id="if-we-now-call-member-function"
//
// - value class data step module class pattern rule list case value hint section
// value case
// - structure example pattern example function

// %% tags=["keep"]
context.SetStrategy(std::make_unique<ConcreteStrategyB>());

// %% [markdown] lang="en" tags=["voiceover"] slide_id="then-we-exchange-strategy"
//
// - module function structure class pattern hint function data text
// - text value class list approach section section data topic approach structure

// %% tags=["keep"]
std::cout << context.ContextInterface() << "\n";

// %% [markdown] lang="en" tags=["voiceover"] slide_id="and-if-we-call"
//
// - case section module number case case case step task section structure step
// - list pattern module list class

// %% [markdown] lang="en" tags=["subslide"] slide_id="static-strategy-pattern-policy"
//
// ### List Text Value List Step Topic Task Step List
//
// - approach module module task pattern step number hint
// - number hint case section content value
// - value content case step rule text value task number
// - content step text task structure

// %% [markdown] lang="en" tags=["voiceover"] slide_id="the-most-common-variant-static"
//
// - number module content approach class step approach structure value
// rule text section task
// - section rule class step structure value task data structure class
// - topic section task hint step number pattern number topic
// - hint approach rule content data case step example content topic data pattern
// topic example task section task hint example
// rule list task number list task function value data content
// approach module topic value approach value approach class value case value
// - approach example number section number section function approach

// %% tags=["keep", "subslide"] slide_id="class-concretestaticstrategya"
class ConcreteStaticStrategyA
{
public:
    static std::string AlgorithmInterface(int dataForAlgorithm)
    {
        return "Static Strategy A";
    }
};

// %% tags=["keep"]
class ConcreteStaticStrategyB
{
public:
    static std::string AlgorithmInterface(int dataForAlgorithm)
    {
        return "Static Strategy B";
    }
};

// %% [markdown] lang="en" tags=["voiceover"] slide_id="here-two-concrete-strategies"
//
// - section text topic case function class value task task
// section value class topic value function value
// function case list list value task data hint content
// - list step function pattern approach rule module task rule text example
// data task value approach case step rule
// example step rule data data step list number data pattern structure number
// section value module
// section class approach step pattern content pattern approach data section
// number rule task data structure topic function case class

// %% tags=["keep", "subslide"] slide_id="template"
template <typename ConcreteStrategy>
class StaticContext
{
public:
    std::string ContextInterface()
    {
        return ConcreteStrategy::AlgorithmInterface(myDataForAlgorithm_);
    }

private:
    int myDataForAlgorithm_{42};
};

// %% [markdown] lang="en" tags=["voiceover"] slide_id="the-context-now-template-class"
//
// - class topic section example pattern
// text rule hint hint function step hint
// list class function approach pattern structure topic number content case module
// value rule list hint section topic step step
// value data class rule example task case step
// topic example value data case structure number pattern
// rule list task number list task function value data content
// - structure hint case hint rule text number task pattern

// %% tags=["keep", "subslide"] slide_id="staticcontext-staticcontexta"
StaticContext<ConcreteStaticStrategyA> staticContextA;

// %% [markdown] lang="en" tags=["voiceover"] slide_id="here-we-now-see-static-pattern"
//
// - text step list content case text text
// - rule case function number section section approach
// function topic section text value module structure approach section

// %% tags=["keep"]
std::cout << staticContextA.ContextInterface() << "\n";

// %% [markdown] lang="en" tags=["voiceover"] slide_id="if-we-now-call"
//
// - case structure task module rule list pattern number text rule
// - section function function pattern case section step
// - structure text step task hint content module rule section

// %% tags=["keep"]
StaticContext<ConcreteStaticStrategyB> staticContextB;

// %% [markdown] lang="en" tags=["voiceover"] slide_id="we-can-no-longer-exchange"
//
// - function list step function case topic pattern class
// step number approach structure list data case case value
// - approach hint data step rule topic list module example approach task

// %% tags=["keep"]
std::cout << staticContextB.ContextInterface() << "\n";

// %% [markdown] lang="en" tags=["voiceover"] slide_id="the-new-strategy-now-returns"
//
// - hint number content pattern case number number list class example
// content function task hint section task case number section module hint content
// function class rule approach approach class class

// %% [markdown] lang="en" tags=["subslide"] slide_id="comparison-classic-vs-static"
//
// ### Section Number Content Function Class Value Rule
//
// task step example task approach
// section rule content topic function
// function task approach list list module class rule module topic task text number
// list step number text text hint hint list data section step case section
// module hint text section hint class text case text pattern step hint case module
// number case data topic step example section rule pattern
// approach content structure step list text data content

// %% [markdown] lang="en" tags=["voiceover"] slide_id="here-overview-most-important"
//
// - data section section example section structure structure structure example
// task section
// - class hint step pattern approach topic pattern case case value data rule task
// text topic module text function
// - case function example structure function pattern value data text function
// data topic list module step function
// - topic data structure task section class list task rule text function module
// value hint number text hint task value
// text task section number approach value list text text value topic module
// approach section topic pattern
// module value rule module structure text value number
// - task topic section number step value example step approach
// example text list function section hint section number text step list
// value topic example
// number number task step rule case case section text class pattern number
// - case example hint rule content hint approach step structure value data content
// example topic function section approach

// %% [markdown] lang="en" tags=["subslide"] slide_id="stateful-strategies"
//
// ### List Content Approach
//
// - structure text example case list step
// - value data module task value
// rule text data task hint function number text
// list text data content section function function
// - content example function data approach data text

// %% [markdown] lang="en" tags=["voiceover"] slide_id="stateless-strategies-policy"
//
// - list task text class example step task list topic content data topic
// structure
// task structure structure topic pattern text case list content list
// - topic text data value data task module pattern topic module section
// text case
// - section rule value rule number pattern
// function list value case step data hint data number number pattern
// function text pattern
// - content example function data approach data text

// %% tags=["keep", "subslide"] slide_id="class-countingstrategya"
class CountingStrategyA
{
public:
    std::string AlgorithmInterface(int dataForAlgorithm)
    {
        ++callCount_;
        return "Strategy A (call #" + std::to_string(callCount_) + ")";
    }

    int GetCallCount() const { return callCount_; }

private:
    int callCount_{0};
};

// %% tags=["keep"]
class CountingStrategyB
{
public:
    std::string AlgorithmInterface(int dataForAlgorithm)
    {
        ++callCount_;
        return "Strategy B (call #" + std::to_string(callCount_) + ")";
    }

    int GetCallCount() const { return callCount_; }

private:
    int callCount_{0};
};

// %% [markdown] lang="en" tags=["voiceover"] slide_id="here-we-see-two-stateful"
//
// - value task class class data data example
// number text hint case example content structure hint
// section function text value module section section module structure task
// module case case pattern module
// section content structure task rule structure
// hint number step structure task value hint number approach module

// %% tags=["keep", "subslide"] slide_id="template-2"
template <typename ConcreteStrategy>
class StatefulContext
{
public:
    std::string ContextInterface()
    {
        return strategy_.AlgorithmInterface(myDataForAlgorithm_);
    }

    const ConcreteStrategy& GetStrategy() const { return strategy_; }

private:
    int myDataForAlgorithm_{42};
    ConcreteStrategy strategy_;
};

// %% [markdown] lang="en" tags=["voiceover"] slide_id="the-statefulcontext-stores"
//
// - hint value text step data content data task pattern content list
// function class content structure list hint section pattern data number hint
// example value content approach class step section data structure
// structure function class module function function data data task example example
// function
// - step step list list example task module step module text approach function topic

// %% tags=["keep", "subslide"] slide_id="statefulcontext"
StatefulContext<CountingStrategyA> statefulContext1;
StatefulContext<CountingStrategyA> statefulContext2;
StatefulContext<CountingStrategyB> statefulContext3;

// %% tags=["keep"]
std::cout << statefulContext1.ContextInterface() << "\n";
std::cout << statefulContext1.ContextInterface() << "\n";
std::cout << statefulContext2.ContextInterface() << "\n";
std::cout << statefulContext1.ContextInterface() << "\n";
std::cout << statefulContext3.ContextInterface() << "\n";

// %% tags=["keep"]
std::cout << "Context 1: " << statefulContext1.GetStrategy().GetCallCount() << "\n";
std::cout << "Context 2: " << statefulContext2.GetStrategy().GetCallCount() << "\n";
std::cout << "Context 3: " << statefulContext3.GetStrategy().GetCallCount() << "\n";

// %% [markdown] lang="en" tags=["voiceover"] slide_id="the-different-context"
//
// - section task structure text module topic data function section task text
// rule module function
// - content list class class value list task section approach class structure
// value number case topic example content

// %% [markdown] lang="en" tags=["subslide"] slide_id="example-text-wrapping"
//
// ## Structure Task Structure

// %% [markdown] lang="en" tags=["voiceover"] slide_id="now-we-apply-static-strategy"
//
// - rule value text text topic task topic content text step structure hint
// - structure example list module topic task function example list
// - structure list list data section text content task

// %% tags=["subslide", "keep"] slide_id="include-3"
#include <string>
#include <vector>

// %% tags=["keep"]
class TruncationStrategy
{
public:
    static std::vector<std::string> Wrap(const std::string& text, int width)
    {
        if (text.size() <= width)
        {
            return {text};
        }
        return {text.substr(0, width - 3) + "..."};
    }
};

// %% [markdown] lang="en" tags=["voiceover"] slide_id="here-first-strategy"
//
// - function hint structure function task example approach
// - module example example example section task module function pattern
// - step step number example pattern approach class text step example task

// %% tags=["subslide", "keep"] slide_id="class-breakanywherestrategy"
class BreakAnywhereStrategy
{
public:
    static std::vector<std::string> Wrap(const std::string& text, int width)
    {
        std::string remainingText{text};
        std::vector<std::string> lines;
        while (remainingText.size() > width)
        {
            lines.push_back(remainingText.substr(0, width));
            remainingText = remainingText.substr(width);
        }
        lines.push_back(remainingText);
        return lines;
    }
};

// %% [markdown] lang="en" tags=["voiceover"] slide_id="the-second-strategy"
//
// - structure approach data rule task data function section value text structure
// - topic pattern data pattern number data function text value
// - step module module case step section structure function content section number

// %% tags=["subslide", "keep"] slide_id="class-breakonspacestrategy"
class BreakOnSpaceStrategy
{
public:
    static std::vector<std::string> Wrap(const std::string& text, int width)
    {
        std::vector<std::string> lines;
        std::string remainingText{text};
        while (remainingText.size() > width)
        {
            auto pos = remainingText.find_last_of(' ', width);
            if (pos == std::string::npos)
            {
                pos = width;
            }
            lines.push_back(remainingText.substr(0, pos));
            remainingText = remainingText.substr(pos + 1);
        }
        lines.push_back(remainingText);
        return lines;
    }
};

// %% [markdown] lang="en" tags=["voiceover"] slide_id="and-finally"
//
// - example example number content text topic list value list structure section

// %% tags=["keep", "subslide"] slide_id="class-blogpost"
class BlogPost
{
public:
    BlogPost(
        const std::string& author, const std::string& title, const std::string& text
    )
        : author_{author}, title_{title}, text_{text}
    {}

    const std::string& GetAuthor() const { return author_; }
    const std::string& GetTitle() const { return title_; }
    const std::string& GetText() const { return text_; }

private:
    std::string author_;
    std::string title_;
    std::string text_;
};

// %% [markdown] lang="en" tags=["voiceover"] slide_id="you-already-know-class"
//
// - data module approach step number class module example topic approach value
// value value step text
// - content module topic example value topic content

// %% tags=["keep", "subslide"] slide_id="template-3"
template <typename TextWrapStrategy>
class Blog
{
public:
    void Print(int width)
    {
        for (const auto& post : posts_)
        {
            std::cout << std::string(width, '-') << "\n";
            std::cout << "Title: " << post.GetTitle() << "\n";
            std::cout << "Author: " << post.GetAuthor() << "\n";
            for (const auto& line : TextWrapStrategy::Wrap(post.GetText(), width))
            {
                std::cout << line << "\n";
            }
            std::cout << std::string(width, '-') << "\n";
        }
    }

    void AddPost(const BlogPost& post) { posts_.push_back(post); }

private:
    std::vector<BlogPost> posts_;
};

// %% [markdown] lang="en" tags=["voiceover"] slide_id="blog-now-template-class"
//
// - section text content text approach content hint hint case class
// step number case task number class list data list pattern function number
// text data list rule function
// - topic structure list number value approach structure example structure function
// content pattern function example step number case text step section structure
// class approach

// %% tags=["keep", "subslide"] slide_id="std-string-firstpost"
std::string firstPost{
    "This is the text of my first post. This is the text of my first post. This is "
    "the text of my first post. This is the text of my first post. This is the text "
    "of my first post. This is the text of my first post. This is the text of my first "
    "post. This is the text of my first post."
};
std::string secondPost{
    "This is my second post. This is my second post. This is my second post. This is "
    "my second post. This is my second post. This is my second post. This is my second "
    "post. This is my second post. This is my second post. This is my second post. "
    "This is my second post. This is my second post. "
};

// %% [markdown] lang="en" tags=["voiceover"] slide_id="here-example-posts-we-will-use"
//
// - function list example number module section

// %% tags=["keep", "subslide"] slide_id="template-4"
template <typename TruncationStrategy>
Blog<TruncationStrategy> MakeBlog()
{
    Blog<TruncationStrategy> blog;

    blog.AddPost({"John Doe", "My first post", firstPost});
    blog.AddPost({"Jane Doe", "My second post", secondPost});
    return blog;
}

// %% [markdown] lang="en" tags=["voiceover"] slide_id="we-define-factory-function"
//
// - list module task data example function number task topic text module value
// value value text
// structure structure module rule list
// class class section task rule function topic structure
// number number function content module class task number data data hint task
// - section list function data example task task pattern data task hint
// hint task hint case content topic module step structure

// %% tags=["keep", "subslide"] slide_id="blog-blog1-makeblog"
Blog<TruncationStrategy> blog1{MakeBlog<TruncationStrategy>()};

// %% tags=["keep"]
blog1.Print(40);

// %% [markdown] lang="en" tags=["voiceover"] slide_id="now-we-create-blog"
//
// - task rule hint step case topic data data function
// - hint example content function data example

// %% tags=["keep", "subslide"] slide_id="blog-blog2-makeblog"
Blog<BreakAnywhereStrategy> blog2{MakeBlog<BreakAnywhereStrategy>()};

// %% tags=["keep"]
blog2.Print(40);

// %% [markdown] lang="en" tags=["voiceover"] slide_id="and-here-blog"
//
// - data function value list approach list structure
// - structure task rule structure function

// %% tags=["keep", "subslide"] slide_id="blog-blog3-makeblog"
Blog<BreakOnSpaceStrategy> blog3{MakeBlog<BreakOnSpaceStrategy>()};

// %% tags=["keep"]
blog3.Print(40);

// %% [markdown] lang="en" tags=["voiceover"] slide_id="and-finally-blog"
//
// - list list number hint example rule approach module
// - data step section function class content
// - class approach example section class structure rule case case module rule
// number case pattern
// - value structure list data example example function list approach data
// module structure
// - class topic pattern task content case case content data number data
// module data rule content
// - rule text text function module structure rule task topic approach class
// structure function structure approach example
// text structure step pattern class
// structure number step approach value module topic list rule topic content hint

// %% [markdown] lang="en" tags=["subslide"] slide_id="concepts-static-strategies-c"
//
// ### Data Module Step Value Section Function
//
// data section structure number class pattern pattern list rule
// - data data class data
// - section pattern text example hint
// - class example case class list section case hint value text

// %% [markdown] lang="en" tags=["voiceover"] slide_id="so-far-interface-strategies"
//
// - example structure pattern example rule number approach text
// - data rule example list content value module example number data hint approach
// hint number topic
// - data section structure number class pattern pattern list rule
// - hint list hint content task
// topic step class class module
// case value topic approach topic class
// value step function data class approach hint topic list topic step text section
// value step task rule class task example

// %% tags=["keep", "subslide"] slide_id="include-4"
#include <concepts>

// %% tags=["keep"]
template <typename T>
concept TextWrapStrategy = requires(const std::string& text, int width) {
    { T::Wrap(text, width) } -> std::convertible_to<std::vector<std::string>>;
};

// %% [markdown] lang="en" tags=["voiceover"] slide_id="here-we-define-concept"
//
// - hint case step list example text structure structure rule class data
// pattern number approach
// - pattern content topic rule section content task
// list topic hint list text function value task function pattern class data topic
// approach hint data function example text function topic data topic data task pattern

// %% tags=["keep", "subslide"] slide_id="template-5"
template <TextWrapStrategy Strategy>
class ConceptBlog
{
public:
    void Print(int width)
    {
        for (const auto& post : posts_)
        {
            std::cout << std::string(width, '-') << "\n";
            std::cout << "Title: " << post.GetTitle() << "\n";
            std::cout << "Author: " << post.GetAuthor() << "\n";
            for (const auto& line : Strategy::Wrap(post.GetText(), width))
            {
                std::cout << line << "\n";
            }
            std::cout << std::string(width, '-') << "\n";
        }
    }

    void AddPost(const BlogPost& post) { posts_.push_back(post); }

private:
    std::vector<BlogPost> posts_;
};

// %% [markdown] lang="en" tags=["voiceover"] slide_id="the-class-conceptblog"
//
// - function pattern hint structure hint data rule section section
// function approach section number class module approach case number number
// text data list rule function
// class case class module list content class approach task
// task data function module
// - rule hint example data data value module example structure task list class
// content approach list rule function content pattern task data

// %% tags=["keep", "subslide"] slide_id="template-6"
template <TextWrapStrategy Strategy>
ConceptBlog<Strategy> MakeConceptBlog()
{
    ConceptBlog<Strategy> blog;
    blog.AddPost({"John Doe", "My first post", firstPost});
    blog.AddPost({"Jane Doe", "My second post", secondPost});

    return blog;
}

// %% [markdown] lang="en" tags=["voiceover"] slide_id="the-factory-function"
//
// - rule step hint example text module function content case case text approach
// structure structure example
// class text section case section list step example value function

// %% tags=["keep", "subslide"] slide_id="conceptblog-conceptblog1"
ConceptBlog<TruncationStrategy> conceptBlog1{MakeConceptBlog<TruncationStrategy>()};

// %% tags=["keep"]
conceptBlog1.Print(40);

// %% tags=["keep", "subslide"] slide_id="conceptblog-conceptblog2"
ConceptBlog<BreakOnSpaceStrategy> conceptBlog2{MakeConceptBlog<BreakOnSpaceStrategy>()};

// %% tags=["keep"]
conceptBlog2.Print(40);

// %% [markdown] lang="en" tags=["voiceover"] slide_id="here-we-see-how-we-can-use"
//
// - value case content list number case function
// - example data structure data list text value module number step module
// list hint rule content data list text rule hint value task step value pattern
// number example hint
// list module structure rule class class structure structure text structure
// list rule rule function
// - case function step approach value example hint pattern task class example data
// approach function pattern module function data case case module hint topic
// number text number approach

// %% [markdown] lang="en" tags=["subslide"] slide_id="implementation-function"
//
// ### Function Step Approach Section List Function Step

// %% [markdown] lang="en" tags=["voiceover"] slide_id="there-another-way-implement"
//
// - rule data approach task value pattern value class content section
// - pattern value rule list section pattern step
// - data class case step approach content step task task task
// - class hint list function content case approach number class

// %% tags=["keep", "subslide"] slide_id="template-7"
template <
    std::vector<std::string> TextWrapStrategyFun(const std::string& text, int width)>
class FunBlog
{
public:
    void Print(int width)
    {

        for (const auto& post : posts_)
        {
            std::cout << std::string(width, '-') << "\n";
            std::cout << "Title: " << post.GetTitle() << "\n";
            std::cout << "Author: " << post.GetAuthor() << "\n";
            for (const auto& line : TextWrapStrategyFun(post.GetText(), width))
            {
                std::cout << line << "\n";
            }
            std::cout << std::string(width, '-') << "\n";
        }
    }

    void AddPost(const BlogPost& post) { posts_.push_back(post); }

private:
    std::vector<BlogPost> posts_;
};

// %% [markdown] lang="en" tags=["voiceover"] slide_id="here-funblog-template-function"
//
// - data content step structure approach structure pattern rule
// - text data function value function structure task module topic content list
// hint content step content hint step class pattern value
// - structure section function section class value value content approach
// - class topic number step case section pattern function structure task module
// case data module approach case number approach text rule module

// %% tags=["keep", "subslide"] slide_id="template-8"
template <
    std::vector<std::string> TextWrapStrategyFun(const std::string& text, int width)>
FunBlog<TextWrapStrategyFun> MakeFunBlog()
{
    FunBlog<TextWrapStrategyFun> blog;

    blog.AddPost({"John Doe", "My first post", firstPost});
    blog.AddPost({"Jane Doe", "My second post", secondPost});
    return blog;
}

// %% [markdown] lang="en" tags=["voiceover"] slide_id="let-s-define-factory-function"
//
// - pattern module approach list module case case class case list hint topic
// structure hint module
// - module section content function section step task step rule approach module
// text section approach

// %% tags=["keep", "subslide"] slide_id="std-vector-truncatelines-const"
std::vector<std::string> TruncateLines(const std::string& text, int width)
{
    if (text.size() <= width)
    {
        return {text};
    }
    return {text.substr(0, width - 3) + "..."};
}

// %% [markdown] lang="en" tags=["voiceover"] slide_id="here-free-function"
//
// - step class list step task approach data module
// - data content example case number class structure section data function
// - rule task case hint example step number text section

// %% tags=["keep"]
auto funBlog{MakeFunBlog<TruncateLines>()};

// %% tags=["keep"]
funBlog.Print(40);

// %% [markdown] lang="en" tags=["voiceover"] slide_id="here-we-pass-function"
//
// - topic list data data list pattern section value topic structure
// - content content class example section data case case approach
// - function pattern list text task example section class structure function
// - rule text text pattern number list
// list section example case value text value content
// section list pattern rule rule number case text step number structure hint
// topic value

// %% [markdown] lang="en" tags=["subslide"] slide_id="functors-as-strategies"
//
// ### Task Topic Step Hint Example
//
// - task number module class case task content task function list
// number function
// - approach function example rule example module

// %% tags=["keep"]
class FunTruncateLinesStrategy
{
public:
    std::vector<std::string> operator()(const std::string& text, int width)
    {
        if (text.size() <= width)
        {
            return {text};
        }
        return {text.substr(0, width - 3) + "..."};
    }
};

// %% [markdown] lang="en" tags=["voiceover"] slide_id="functors-classes-that"
//
// - task number module class case task content task function list
// number function
// data hint content approach text list list step module structure content
// - function data function pattern function section class rule approach structure
// content topic module rule step step list structure
// number rule function module task step task rule
// - hint example value case topic text topic hint list structure data
// structure class content pattern section pattern value approach class

// %% tags=["keep", "subslide"] slide_id="funtruncatelinesstrategy"
FunTruncateLinesStrategy funStrategy{};

// %% tags=["keep"]
for (const auto& line : funStrategy(firstPost, 40))
{
    std::cout << line << "\n";
}

// %% [markdown] lang="en" tags=["voiceover"] slide_id="here-you-see-how-we-can-use"
//
// - step pattern section rule approach class
// hint case number approach data rule approach
// pattern list structure number list structure pattern step task hint step pattern

// %% tags=["keep"]
// alpha beta gamma gamma alpha omega unit

// %% [markdown] lang="en" tags=["voiceover"] slide_id="the-commented-out-code-shows"
//
// - value function approach data rule list step approach value module
// class data structure example pattern
// hint case number value approach structure step
// approach list module approach case function pattern content task content
// value approach structure list task structure task pattern pattern list section data
// content step topic topic topic
// structure hint rule topic number
// - hint step function number data value case rule approach rule function
// function case function

// %% [markdown] lang="en" tags=["subslide"] slide_id="implementation-function-object"
//
// ### Rule Text Step List Section Content Content

// %% [markdown] lang="en" tags=["voiceover"] slide_id="to-use-functors-we-need"
//
// - content approach structure list hint example
// - topic pattern list approach class section example
// - case text hint data module class content data list module

// %% tags=["keep", "subslide"] slide_id="template-9"
template <typename TextWrapStrategy>
class FunBlog2
{
public:
    explicit FunBlog2(TextWrapStrategy strategy = {}) : strategy_{std::move(strategy)} {}

    void Print(int width)
    {
        for (const auto& post : posts_)
        {
            std::cout << std::string(width, '-') << "\n";
            std::cout << "Title: " << post.GetTitle() << "\n";
            std::cout << "Author: " << post.GetAuthor() << "\n";
            for (const auto& line : strategy_(post.GetText(), width))
            {
                std::cout << line << "\n";
            }
            std::cout << std::string(width, '-') << "\n";
        }
    }

    void AddPost(const BlogPost& post) { posts_.push_back(post); }

private:
    std::vector<BlogPost> posts_{};
    TextWrapStrategy strategy_{};
};

// %% [markdown] lang="en" tags=["voiceover"] slide_id="here-funblog2-type-template"
//
// - structure task structure module topic class approach
// - rule topic data value structure rule section pattern content structure
// - case value structure data section hint class content data function class section
// structure example data function text section function data content rule data
// example structure number number hint value number data rule section number structure
// value number text step list class section task
// topic number topic approach topic value case number structure section section
// structure function
// - structure topic module module module text structure structure class step example
// approach pattern text

// %% tags=["keep", "subslide"] slide_id="template-10"
template <typename TextWrapStrategy>
FunBlog2<TextWrapStrategy> MakeFunBlog2(TextWrapStrategy strategy = {})
{
    FunBlog2<TextWrapStrategy> blog{strategy};

    blog.AddPost({"John Doe", "My first post", firstPost});
    blog.AddPost({"Jane Doe", "My second post", secondPost});
    return blog;
}

// %% [markdown] lang="en" tags=["voiceover"] slide_id="we-again-define-factory"
//
// - example text text pattern approach content data number
// - hint example case content value value list topic text data
// - structure step text case section structure value text


// %% tags=["keep", "subslide"] slide_id="auto-funblog2-makefunblog2"
auto funBlog2{MakeFunBlog2<FunTruncateLinesStrategy>()};

// %% tags=["keep"]
funBlog2.Print(40);

// %% [markdown] lang="en" tags=["voiceover"] slide_id="here-we-create-funblog2"
//
// - function step number section pattern function step value module
// - topic example structure approach pattern list value
// - text list approach topic approach
// content value content example module module pattern example list case
// - module class topic case rule structure number hint module rule example text
// task function class text case step topic topic number step rule module case pattern
// module function class

// %% tags=["keep"]
auto funBlog3{MakeFunBlog2<>([] (const std::string& text, int width) -> std::vector<std::string> {
    if (text.size() <= width)
    {
        return {text};
    }
    return {text.substr(0, width - 3) + "..."};
})};

// %% tags=["keep"]
funBlog3.Print(40);

// %% [markdown] lang="en" tags=["voiceover"] slide_id="here-we-use-lambda-strategy"
//
// - function value class number structure
// - module number data task section step function structure case number section task
// - value rule value module rule list class case section number approach task
// number section

// %% tags=["keep", "subslide"] slide_id="auto-lambdastrategy-const-std"
auto LambdaStrategy{[](const std::string& text, int width) -> std::vector<std::string> {
    if (text.size() <= width)
    {
        return {text};
    }
    return {text.substr(0, width - 3) + "..."};
}};

// %% tags=["keep"]
auto funBlog4{MakeFunBlog2<decltype(LambdaStrategy)>()};
funBlog4.Print(40);

// %% [markdown] lang="en" tags=["voiceover"] slide_id="by-way-we-can-also-use-lambdas"
//
// - structure pattern approach task data structure step class task value function
// number case class
// structure class topic section topic class structure text data hint
// pattern rule step content pattern class class step list content
// - topic approach number structure value case class pattern module data module list text
// text list
// list pattern number topic task task text pattern module
// hint structure module approach rule rule rule task section value section module
// function topic task rule

// %% tags=["keep", "subslide"] slide_id="auto-funblog5-makefunblog2"
auto funBlog5{MakeFunBlog2(TruncateLines)};

// %% tags=["keep"]
funBlog5.Print(40);

// %% [markdown] lang="en" tags=["voiceover"] slide_id="finally-we-can-also-use-free"
//
// - step section case rule list topic structure approach module text number
// function example pattern pattern approach case case
// content number topic hint rule rule number section example example structure
// approach structure value class content
// - section example module list data approach text example module rule pattern
// function value value content value topic
// - rule example number text example text topic value approach module
// value step hint content case module approach
// example topic list case approach structure value topic number section example
// structure list value rule pattern

// %% tags=["keep", "subslide"] slide_id="funblog2-const-std-string-text"
FunBlog2<std::vector<std::string> (*)(const std::string &text, int width)> funBlog6{MakeFunBlog2(TruncateLines)};

// %% tags=["keep"]
funBlog6.Print(40);

// %% [markdown] lang="en" tags=["voiceover"] slide_id="here-explicit-notation"
//
// - class structure number number class module rule module pattern
// - section approach function class value class text rule content task approach
// pattern task case number example hint pattern class data
// - rule approach topic module list example task function
// structure module text list approach data pattern example case
// structure list
// topic pattern topic
// step step function number
// class rule class module topic hint rule number class function section approach
// example structure content content rule task rule module task task list value
// case example class data

// %% [markdown] lang="en" tags=["subslide"] slide_id="when-to-use-which-variant"
//
// ### Rule Content Case Task Hint
//
// structure topic approach function
// number number number list step
// structure number structure structure approach task
// rule rule module data number pattern section
// text data module module step topic text approach
// content example approach pattern structure pattern hint hint
// topic function function approach number module example
//
// task number topic text rule pattern class module content step rule case

// %% [markdown] lang="en" tags=["voiceover"] slide_id="here-overview-when-use-which"
//
// - module topic task text topic content case function
// - hint content structure function
// - content hint list content text number class module number pattern class data
// - task list module rule module task approach module
// - pattern data value module task value task value
// - case section data content class task content hint

// %% [markdown] lang="en" tags=["subslide"] slide_id="summary-static-strategy"
//
// ## Function Data Content Example Example
//
// - approach example text topic number example topic hint approach structure
// structure task task example step value
// - function section structure example function case pattern list number structure
// - section structure step rule topic number
// - hint module function data pattern class hint example
// - content example list pattern value case section structure example
// - pattern module rule data pattern task hint
// - section number approach function task example approach rule function
