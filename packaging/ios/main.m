#if __has_include(<UIKit/UIKit.h>)
#import <UIKit/UIKit.h>
#import <WebKit/WebKit.h>
#else
#import "interfaces.h"
#endif

@interface ShopDelegate : NSObject <UIApplicationDelegate>
@property(nonatomic,strong) UIWindow *window;
@end

@implementation ShopDelegate
- (BOOL)application:(UIApplication *)application didFinishLaunchingWithOptions:(NSDictionary *)options {
    CGRect frame = [[UIScreen mainScreen] bounds];
    self.window = [[UIWindow alloc] initWithFrame:frame];
    UIViewController *controller = [[UIViewController alloc] init];
    WKWebViewConfiguration *config = [[WKWebViewConfiguration alloc] init];
    config.mediaTypesRequiringUserActionForPlayback = 0;
    WKWebView *browser = [[WKWebView alloc] initWithFrame:frame configuration:config];
    controller.view = browser;
    self.window.rootViewController = controller;
    [self.window makeKeyAndVisible];
    NSString *path = [[NSBundle mainBundle] pathForResource:@"index" ofType:@"html"];
    NSString *page = [NSString stringWithContentsOfFile:path encoding:NSUTF8StringEncoding error:0];
    [browser loadHTMLString:page baseURL:0];
    return 1;
}
@end

int main(int argc, char **argv) {
    @autoreleasepool {
        return UIApplicationMain(argc, argv, 0, @"ShopDelegate");
    }
}
