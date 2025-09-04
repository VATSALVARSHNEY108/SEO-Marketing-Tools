import streamlit as st

# Page configuration
st.set_page_config(
    page_title="Digital Marketing & SEO Tools Dashboard",
    page_icon="📊",
    layout="wide"
)

# Initialize session state for tracking clicked tools
if 'clicked_tools' not in st.session_state:
    st.session_state.clicked_tools = []


def create_tool_button(tool_name, category, url):
    """Create a clickable tool button that opens website in new tab"""
    if st.button(tool_name, key=f"{category}_{tool_name}", use_container_width=True):
        if tool_name not in st.session_state.clicked_tools:
            st.session_state.clicked_tools.append(tool_name)
        st.markdown(f'<script>window.open("{url}", "_blank");</script>', unsafe_allow_html=True)
        st.success(f"Opening {tool_name} in new tab...")
        st.markdown(f"If it doesn't open automatically, [click here]({url})")


def main():
    st.title("🚀 Digital Marketing & SEO Tools Dashboard")
    st.markdown("Click on any tool below to select it and get more information.")

    # Display recently clicked tools
    if st.session_state.clicked_tools:
        st.sidebar.header("Recently Selected Tools")
        for tool in st.session_state.clicked_tools[-10:]:  # Show last 10
            st.sidebar.write(f"• {tool}")
        if st.sidebar.button("Clear History"):
            st.session_state.clicked_tools = []
            st.rerun()

    # SEO Tools Section
    st.header("🔍 SEO Tools")

    # Website SEO Audits
    st.subheader("1. Website SEO Audits")
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        create_tool_button("Ultimate Site Audit", "SEO Tools", "https://www.ultimatesiteaudit.com")
        create_tool_button("Marketing Ping SEO Report", "SEO Tools", "https://www.marketingping.com")
    with col2:
        create_tool_button("SEMrush", "SEO Tools", "https://www.semrush.com")
        create_tool_button("Ahrefs", "SEO Tools", "https://ahrefs.com")
    with col3:
        create_tool_button("Screaming Frog", "SEO Tools", "https://www.screamingfrog.co.uk/seo-spider/")
        create_tool_button("DeepCrawl", "SEO Tools", "https://www.deepcrawl.com")
    with col4:
        create_tool_button("Sitebulb", "SEO Tools", "https://sitebulb.com")
        create_tool_button("OnPage.org", "SEO Tools", "https://en.onpage.org")

    # Keyword Research Tools
    st.subheader("2. Keyword Research Tools")
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        create_tool_button("Google Keyword Planner", "SEO Tools", "https://ads.google.com/home/tools/keyword-planner/")
        create_tool_button("Ahrefs Keyword Explorer", "SEO Tools", "https://ahrefs.com/keywords-explorer")
    with col2:
        create_tool_button("SEMrush Keyword Magic Tool", "SEO Tools", "https://www.semrush.com/analytics/keywordmagic/")
        create_tool_button("Moz Keyword Explorer", "SEO Tools", "https://moz.com/explorer")
    with col3:
        create_tool_button("KWFinder", "SEO Tools", "https://kwfinder.com")
        create_tool_button("KeywordTool.io", "SEO Tools", "https://keywordtool.io")
    with col4:
        create_tool_button("Ubersuggest", "SEO Tools", "https://neilpatel.com/ubersuggest/")
        create_tool_button("AnswerThePublic", "SEO Tools", "https://answerthepublic.com")

    # Rank Tracking Tools
    st.subheader("3. Rank Tracking Tools")
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        create_tool_button("Ahrefs Rank Tracker", "SEO Tools", "https://ahrefs.com/rank-tracker")
        create_tool_button("SEMrush Position Tracking", "SEO Tools", "https://www.semrush.com/analytics/positions/")
    with col2:
        create_tool_button("AccuRanker", "SEO Tools", "https://www.accuranker.com")
        create_tool_button("SERPWatcher", "SEO Tools", "https://serpwatcher.com")
    with col3:
        create_tool_button("ProRankTracker", "SEO Tools", "https://proranktracker.com")
        create_tool_button("AuthorityLabs", "SEO Tools", "https://authoritylabs.com")
    with col4:
        create_tool_button("Wincher", "SEO Tools", "https://wincher.com")
        create_tool_button("Nightwatch", "SEO Tools", "https://nightwatch.io")

    # On-Page SEO Tools
    st.subheader("4. On-Page SEO Tools")
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        create_tool_button("Yoast SEO (WordPress)", "SEO Tools", "https://yoast.com")
        create_tool_button("Rank Math (WordPress)", "SEO Tools", "https://rankmath.com")
    with col2:
        create_tool_button("All in One SEO", "SEO Tools", "https://aioseo.com")
        create_tool_button("SEOPress", "SEO Tools", "https://seopress.org")
    with col3:
        create_tool_button("SurferSEO", "SEO Tools", "https://surferseo.com")
        create_tool_button("Clearscope", "SEO Tools", "https://www.clearscope.io")
    with col4:
        create_tool_button("MarketMuse", "SEO Tools", "https://www.marketmuse.com")
        create_tool_button("Page Optimizer Pro", "SEO Tools", "https://pageoptimizer.pro")

    # Technical SEO Tools
    st.subheader("5. Technical SEO Tools")
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        create_tool_button("GTmetrix", "SEO Tools", "https://gtmetrix.com")
        create_tool_button("Google PageSpeed Insights", "SEO Tools", "https://pagespeed.web.dev")
    with col2:
        create_tool_button("Pingdom Website Speed Test", "SEO Tools", "https://tools.pingdom.com")
        create_tool_button("WebPageTest", "SEO Tools", "https://www.webpagetest.org")
    with col3:
        create_tool_button("Schema Markup Generator", "SEO Tools", "https://schema-markup-generator.com")
        create_tool_button("Bing Webmaster Tools", "SEO Tools", "https://www.bing.com/webmasters")
    with col4:
        create_tool_button("Google Search Console", "SEO Tools", "https://search.google.com/search-console")
        create_tool_button("Redirect Validator", "SEO Tools", "https://httpstatus.io")

    st.divider()

    # Marketing Tools Section
    st.header("📢 Marketing Tools")

    # Social Media Marketing Tools
    st.subheader("1. Social Media Marketing Tools")
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        create_tool_button("Hootsuite", "Marketing Tools", "https://hootsuite.com")
        create_tool_button("Buffer", "Marketing Tools", "https://buffer.com")
    with col2:
        create_tool_button("Sprout Social", "Marketing Tools", "https://sproutsocial.com")
        create_tool_button("Later", "Marketing Tools", "https://later.com")
    with col3:
        create_tool_button("SocialBee", "Marketing Tools", "https://socialbee.io")
        create_tool_button("CoSchedule", "Marketing Tools", "https://coschedule.com")
    with col4:
        create_tool_button("MeetEdgar", "Marketing Tools", "https://meetedgar.com")
        create_tool_button("Sendible", "Marketing Tools", "https://sendible.com")

    # Email Marketing Tools
    st.subheader("2. Email Marketing Tools")
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        create_tool_button("Mailchimp", "Marketing Tools", "https://mailchimp.com")
        create_tool_button("Constant Contact", "Marketing Tools", "https://www.constantcontact.com")
    with col2:
        create_tool_button("ConvertKit", "Marketing Tools", "https://convertkit.com")
        create_tool_button("ActiveCampaign", "Marketing Tools", "https://www.activecampaign.com")
    with col3:
        create_tool_button("AWeber", "Marketing Tools", "https://www.aweber.com")
        create_tool_button("GetResponse", "Marketing Tools", "https://www.getresponse.com")
    with col4:
        create_tool_button("Campaign Monitor", "Marketing Tools", "https://www.campaignmonitor.com")
        create_tool_button("Drip", "Marketing Tools", "https://www.drip.com")

    # Conversion Rate Optimization Tools
    st.subheader("3. Conversion Rate Optimization Tools")
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        create_tool_button("Hotjar", "Marketing Tools", "https://www.hotjar.com")
        create_tool_button("Optimizely", "Marketing Tools", "https://www.optimizely.com")
    with col2:
        create_tool_button("VWO (Visual Website Optimizer)", "Marketing Tools", "https://vwo.com")
        create_tool_button("Unbounce", "Marketing Tools", "https://unbounce.com")
    with col3:
        create_tool_button("Leadpages", "Marketing Tools", "https://www.leadpages.com")
        create_tool_button("ClickFunnels", "Marketing Tools", "https://www.clickfunnels.com")
    with col4:
        create_tool_button("Crazy Egg", "Marketing Tools", "https://www.crazyegg.com")
        create_tool_button("Lucky Orange", "Marketing Tools", "https://www.luckyorange.com")

    # All-in-One Marketing Tools
    st.subheader("4. All-in-One Marketing Tools")
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        create_tool_button("HubSpot", "Marketing Tools", "https://www.hubspot.com")
        create_tool_button("Marketo", "Marketing Tools", "https://www.marketo.com")
    with col2:
        create_tool_button("Pardot (Salesforce)", "Marketing Tools", "https://www.pardot.com")
        create_tool_button("SharpSpring", "Marketing Tools", "https://sharpspring.com")
    with col3:
        create_tool_button("Act-On", "Marketing Tools", "https://act-on.com")
        create_tool_button("Eloqua (Oracle)", "Marketing Tools", "https://www.oracle.com/cx/marketing/automation/")
    with col4:
        create_tool_button("Infusionsoft", "Marketing Tools", "https://keap.com")
        create_tool_button("Ontraport", "Marketing Tools", "https://ontraport.com")

    st.divider()

    # Analytics & Tracking Tools
    st.header("📊 Analytics & Tracking Tools")
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        create_tool_button("Google Analytics", "Analytics Tools", "https://analytics.google.com")
        create_tool_button("Adobe Analytics", "Analytics Tools",
                           "https://business.adobe.com/products/analytics/adobe-analytics.html")
    with col2:
        create_tool_button("Mixpanel", "Analytics Tools", "https://mixpanel.com")
        create_tool_button("Kissmetrics", "Analytics Tools", "https://www.kissmetrics.io")
    with col3:
        create_tool_button("Segment", "Analytics Tools", "https://segment.com")
        create_tool_button("Amplitude", "Analytics Tools", "https://amplitude.com")
    with col4:
        create_tool_button("Facebook Pixel", "Analytics Tools",
                           "https://www.facebook.com/business/learn/facebook-ads-pixel")
        create_tool_button("Google Tag Manager", "Analytics Tools", "https://tagmanager.google.com")

    st.divider()

    # Conversion Rate Optimization (CRO) Tools
    st.header("🔄 Conversion Rate Optimization (CRO) Tools")
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        create_tool_button("Google Optimize", "CRO Tools", "https://optimize.google.com")
        create_tool_button("A/B Testing", "CRO Tools", "https://www.optimizely.com")
    with col2:
        create_tool_button("Heatmaps", "CRO Tools", "https://www.hotjar.com")
        create_tool_button("User Session Recordings", "CRO Tools", "https://www.fullstory.com")
    with col3:
        create_tool_button("Surveys", "CRO Tools", "https://www.surveymonkey.com")
        create_tool_button("Feedback Tools", "CRO Tools", "https://www.usabilla.com")
    with col4:
        create_tool_button("Form Analytics", "CRO Tools", "https://www.formisimo.com")
        create_tool_button("Conversion Funnel Analysis", "CRO Tools", "https://mixpanel.com")

    st.divider()

    # Content Performance Management (CPM) Tools
    st.header("📝 Content Performance Management (CPM) Tools")
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        create_tool_button("BuzzSumo", "CPM Tools", "https://buzzsumo.com")
        create_tool_button("Content Calendar", "CPM Tools", "https://coschedule.com")
    with col2:
        create_tool_button("Grammarly", "CPM Tools", "https://www.grammarly.com")
        create_tool_button("Hemingway Editor", "CPM Tools", "https://hemingwayapp.com")
    with col3:
        create_tool_button("Canva", "CPM Tools", "https://www.canva.com")
        create_tool_button("Unsplash", "CPM Tools", "https://unsplash.com")
    with col4:
        create_tool_button("Pexels", "CPM Tools", "https://www.pexels.com")
        create_tool_button("Blog Tools", "CPM Tools", "https://wordpress.com")

    st.divider()

    # Affiliate Marketing Tools
    st.header("🤝 Affiliate Marketing Tools")
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        create_tool_button("ShareASale", "Affiliate Tools", "https://www.shareasale.com")
        create_tool_button("Commission Junction", "Affiliate Tools", "https://www.cj.com")
    with col2:
        create_tool_button("ClickBank", "Affiliate Tools", "https://www.clickbank.com")
        create_tool_button("Amazon Associates", "Affiliate Tools", "https://affiliate-program.amazon.com")
    with col3:
        create_tool_button("Impact Radius", "Affiliate Tools", "https://impact.com")
        create_tool_button("PartnerStack", "Affiliate Tools", "https://partnerstack.com")
    with col4:
        create_tool_button("Post Affiliate Pro", "Affiliate Tools", "https://www.postaffiliatepro.com")
        create_tool_button("HasOffers", "Affiliate Tools", "https://www.tune.com")

    st.divider()

    # Miscellaneous Marketing Tools
    st.header("🛠️ Miscellaneous Marketing Tools")
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        create_tool_button("Zapier", "Misc Tools", "https://zapier.com")
        create_tool_button("IFTTT", "Misc Tools", "https://ifttt.com")
    with col2:
        create_tool_button("Typeform", "Misc Tools", "https://www.typeform.com")
        create_tool_button("SurveyMonkey", "Misc Tools", "https://www.surveymonkey.com")
    with col3:
        create_tool_button("Calendly", "Misc Tools", "https://calendly.com")
        create_tool_button("Acuity Scheduling", "Misc Tools", "https://acuityscheduling.com")
    with col4:
        create_tool_button("Intercom", "Misc Tools", "https://www.intercom.com")
        create_tool_button("Drift", "Misc Tools", "https://www.drift.com")

    st.divider()

    # Other Marketing & SEO Utilities
    st.header("⚙️ Other Marketing & SEO Utilities")
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        create_tool_button("Link Building Tools", "Utilities", "https://ahrefs.com")
        create_tool_button("Citation Building", "Utilities", "https://moz.com/local/search")
    with col2:
        create_tool_button("Competitor Analysis", "Utilities", "https://www.semrush.com")
        create_tool_button("Social Media Monitoring", "Utilities", "https://mention.com")
    with col3:
        create_tool_button("Reputation Management", "Utilities", "https://www.reputation.com")
        create_tool_button("Local SEO Tools", "Utilities", "https://www.brightlocal.com")
    with col4:
        create_tool_button("Content Distribution", "Utilities", "https://outbrain.com")
        create_tool_button("Influencer Marketing", "Utilities", "https://www.upfluence.com")

    # Additional utilities row
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        create_tool_button("Marketing Automation", "Utilities", "https://www.hubspot.com")
        create_tool_button("Lead Generation", "Utilities", "https://www.leadpages.com")
    with col2:
        create_tool_button("Customer Relationship Management", "Utilities", "https://www.salesforce.com")
        create_tool_button("Project Management", "Utilities", "https://asana.com")
    with col3:
        create_tool_button("Team Collaboration", "Utilities", "https://slack.com")
        create_tool_button("File Sharing", "Utilities", "https://www.dropbox.com")
    with col4:
        create_tool_button("Time Tracking", "Utilities", "https://toggl.com")
        create_tool_button("Productivity Tools", "Utilities", "https://www.notion.so")


if __name__ == "__main__":
    main()
