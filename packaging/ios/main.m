#if __has_include(<UIKit/UIKit.h>)
#import <UIKit/UIKit.h>
#import <WebKit/WebKit.h>
#else
#import "interfaces.h"
#endif

@interface ShopDelegate : NSObject <UIApplicationDelegate>
@end

@implementation ShopDelegate
@end

@interface ShopSceneDelegate : NSObject <UIWindowSceneDelegate, WKNavigationDelegate>
@property(nonatomic,strong) UIWindow *window;
@property(nonatomic,strong) WKWebView *browser;
@property(nonatomic) BOOL retried;
@end

@implementation ShopSceneDelegate

- (void)scene:(UIScene *)scene willConnectToSession:(UISceneSession *)session
      options:(UISceneConnectionOptions *)options {
    self.window = [[UIWindow alloc] initWithWindowScene:(UIWindowScene *)scene];
    UIViewController *controller = [[UIViewController alloc] init];
    WKWebViewConfiguration *config = [[WKWebViewConfiguration alloc] init];
    config.mediaTypesRequiringUserActionForPlayback = 0;
    self.browser = [[WKWebView alloc] initWithFrame:self.window.bounds configuration:config];
    self.browser.navigationDelegate = self;
    controller.view = self.browser;
    self.window.rootViewController = controller;
    [self.window makeKeyAndVisible];
    [self loadPage];
}

- (void)loadPage {
    NSURL *url = [[NSBundle mainBundle] URLForResource:@"index" withExtension:@"html"];
    if (url) {
        [self.browser loadFileURL:url allowingReadAccessToURL:url];
    } else {
        [self showError];
    }
}

- (void)showError {
    [self.browser loadHTMLString:@"<body style='background:#252527;color:white;font:48px system-ui'>couldn’t load skin check. please reopen the app.</body>" baseURL:0];
}

- (void)webViewWebContentProcessDidTerminate:(WKWebView *)webView {
    if (self.retried) {
        [self showError];
        return;
    }
    self.retried = 1;
    [self loadPage];
}
@end

int main(int argc, char **argv) {
    @autoreleasepool {
        return UIApplicationMain(argc, argv, 0, @"ShopDelegate");
    }
}
